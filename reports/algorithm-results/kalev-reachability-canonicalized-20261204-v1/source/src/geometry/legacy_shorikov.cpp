#include <csl/geometry/legacy_shorikov.hpp>

#include <algorithm>
#include <cmath>
#include <limits>
#include <numeric>
#include <string>
#include <utility>

namespace csl::geometry::legacy_shorikov {
namespace {

using Dense = std::vector<Vector>;
using Working = std::vector<Vector>;

struct Counters {
    std::size_t simplex_calls{};
    std::size_t pivots{};
    std::size_t redundant_checks{};
    std::size_t vertex_checks{};
    std::size_t batch_removals{};
};

struct StepResult {
    std::vector<std::size_t> order;
    bool redundant{};
    std::size_t basic_count{};
    std::size_t removed_columns{};
};

enum class SolveFailure { singular_basis, non_finite_arithmetic };
using SolveResult = std::variant<Dense, SolveFailure>;

bool finite(const Vector &values) {
    return std::all_of(values.begin(), values.end(),
                       [](double value) { return std::isfinite(value); });
}

bool finite(const Dense &values) {
    return std::all_of(values.begin(), values.end(), [](const Vector &row) { return finite(row); });
}

bool checked_product(std::size_t left, std::size_t right, std::size_t &result) {
    if (left != 0 && right > std::numeric_limits<std::size_t>::max() / left)
        return false;
    result = left * right;
    return true;
}

std::optional<Stopped> interruption(const Limits &limits, const Counters &counters) {
    if (limits.cancellation.stop_requested())
        return Stopped{StopReason::cancelled, "legacy Shorikov execution cancelled",
                       counters.simplex_calls, counters.pivots};
    if (limits.deadline && std::chrono::steady_clock::now() >= *limits.deadline)
        return Stopped{StopReason::deadline_expired, "legacy Shorikov deadline expired",
                       counters.simplex_calls, counters.pivots};
    return std::nullopt;
}

Stopped stopped(StopReason reason, std::string message, const Counters &counters) {
    return {reason, std::move(message), counters.simplex_calls, counters.pivots};
}

// MATLAB's B\M is an LU solve with partial pivoting. The archived routines
// rebuild that solve from the original signed tableau after every pivot.
SolveResult solve(Dense basis, Dense rhs) {
    const auto rows = basis.size();
    if (rows == 0 || rhs.size() != rows)
        return SolveFailure::singular_basis;
    const auto columns = rhs.front().size();
    if (std::any_of(basis.begin(), basis.end(),
                    [rows](const Vector &row) { return row.size() != rows; }) ||
        std::any_of(rhs.begin(), rhs.end(),
                    [columns](const Vector &row) { return row.size() != columns; }))
        return SolveFailure::singular_basis;

    for (std::size_t column = 0; column < rows; ++column) {
        std::size_t pivot_row = column;
        double pivot_magnitude = 0.0;
        for (std::size_t row = column; row < rows; ++row) {
            const double magnitude = std::abs(basis[row][column]);
            if (!std::isfinite(magnitude))
                return SolveFailure::non_finite_arithmetic;
            if (magnitude > pivot_magnitude) {
                pivot_magnitude = magnitude;
                pivot_row = row;
            }
        }
        if (pivot_magnitude == 0.0)
            return SolveFailure::singular_basis;
        if (pivot_row != column) {
            std::swap(basis[pivot_row], basis[column]);
            std::swap(rhs[pivot_row], rhs[column]);
        }
        const double pivot = basis[column][column];
        for (std::size_t row = column + 1; row < rows; ++row) {
            const double factor = basis[row][column] / pivot;
            if (!std::isfinite(factor))
                return SolveFailure::non_finite_arithmetic;
            basis[row][column] = 0.0;
            for (std::size_t next = column + 1; next < rows; ++next) {
                basis[row][next] -= factor * basis[column][next];
                if (!std::isfinite(basis[row][next]))
                    return SolveFailure::non_finite_arithmetic;
            }
            for (std::size_t next = 0; next < columns; ++next) {
                rhs[row][next] -= factor * rhs[column][next];
                if (!std::isfinite(rhs[row][next]))
                    return SolveFailure::non_finite_arithmetic;
            }
        }
    }

    Dense answer(rows, Vector(columns, 0.0));
    for (std::size_t reverse = rows; reverse > 0; --reverse) {
        const std::size_t row = reverse - 1;
        for (std::size_t column = 0; column < columns; ++column) {
            double value = rhs[row][column];
            for (std::size_t next = row + 1; next < rows; ++next)
                value -= basis[row][next] * answer[next][column];
            value /= basis[row][row];
            if (!std::isfinite(value))
                return SolveFailure::non_finite_arithmetic;
            answer[row][column] = value;
        }
    }
    return answer;
}

std::vector<std::size_t> identity_order(std::size_t count) {
    std::vector<std::size_t> order(count);
    std::iota(order.begin(), order.end(), std::size_t{0});
    return order;
}

Outcome<StepResult> simplex_step(const Working &working, std::size_t candidate,
                                 bool normalized_batch, bool incremental_tableau,
                                 const Limits &limits, Counters &counters) {
    if (auto stop = interruption(limits, counters))
        return *stop;
    if (working.empty() || candidate >= working.size())
        return stopped(StopReason::invalid_input, "invalid legacy simplex candidate", counters);
    const std::size_t count = working.size();
    const std::size_t base_rows = working.front().size();
    if (base_rows == 0 ||
        std::any_of(working.begin(), working.end(), [base_rows](const Vector &column) {
            return column.size() != base_rows || !finite(column);
        }))
        return stopped(StopReason::invalid_input, "invalid legacy simplex tableau column",
                       counters);
    if (base_rows == std::numeric_limits<std::size_t>::max())
        return stopped(StopReason::capacity_limit, "legacy simplex row count overflow", counters);
    const std::size_t constraint_rows = base_rows + (normalized_batch ? 1U : 0U);
    if (constraint_rows == std::numeric_limits<std::size_t>::max())
        return stopped(StopReason::capacity_limit, "legacy simplex constraint count overflow",
                       counters);
    const std::size_t tableau_rows = constraint_rows + 1;
    std::size_t entries{};
    std::size_t basis_entries{};
    if (!checked_product(tableau_rows, count, entries) ||
        (!incremental_tableau && !checked_product(tableau_rows, tableau_rows, basis_entries)) ||
        entries > limits.max_dense_entries ||
        (!incremental_tableau && basis_entries > limits.max_dense_entries))
        return stopped(StopReason::capacity_limit, "legacy simplex dense capacity exceeded",
                       counters);
    if (counters.simplex_calls == limits.max_simplex_calls)
        return stopped(StopReason::simplex_call_limit, "legacy simplex call budget exhausted",
                       counters);
    ++counters.simplex_calls;

    constexpr double epsilon = 1e-6;
    Vector signs(base_rows);
    for (std::size_t row = 0; row < base_rows; ++row)
        signs[row] = working[candidate][row] >= 0.0 ? 1.0 : -1.0;

    Dense tableau(tableau_rows, Vector(count, 0.0));
    for (std::size_t row = 0; row < base_rows; ++row)
        for (std::size_t column = 0; column < count; ++column)
            tableau[row][column] = signs[row] * working[column][row];
    if (normalized_batch)
        std::fill(tableau[base_rows].begin(), tableau[base_rows].end(), 1.0);
    for (std::size_t column = 0; column < count; ++column) {
        double sum = normalized_batch ? 1.0 : 0.0;
        for (std::size_t row = 0; row < base_rows; ++row)
            sum += tableau[row][column];
        tableau[constraint_rows][column] = sum;
    }
    if (!finite(tableau))
        return stopped(StopReason::non_finite_arithmetic, "legacy simplex tableau is nonfinite",
                       counters);

    Dense original;
    Dense basis;
    if (!incremental_tableau) {
        original = tableau;
        basis.assign(tableau_rows, Vector(tableau_rows, 0.0));
        for (std::size_t row = 0; row < tableau_rows; ++row)
            basis[row][row] = 1.0;
    }
    std::vector<std::optional<std::size_t>> basis_columns(constraint_rows);

    for (;;) {
        if (auto stop = interruption(limits, counters))
            return *stop;
        double maximum = -std::numeric_limits<double>::infinity();
        std::size_t entering = count;
        for (std::size_t column = 0; column < count; ++column) {
            if (column == candidate)
                continue;
            const double value = tableau[constraint_rows][column];
            if (!std::isfinite(value))
                return stopped(StopReason::non_finite_arithmetic,
                               "legacy simplex entering price is nonfinite", counters);
            if (value > maximum) {
                maximum = value;
                entering = column;
            }
        }

        if (maximum <= epsilon) {
            const double candidate_price = tableau[constraint_rows][candidate];
            if (!std::isfinite(candidate_price))
                return stopped(StopReason::non_finite_arithmetic,
                               "legacy simplex candidate price is nonfinite", counters);
            if (std::abs(candidate_price) > epsilon)
                return StepResult{identity_order(count), false, 0, 0};

            if (!normalized_batch) {
                auto order = identity_order(count);
                order.erase(order.begin() + static_cast<std::ptrdiff_t>(candidate));
                return StepResult{std::move(order), true, 0, 1};
            }

            std::vector<std::size_t> basic;
            std::vector<unsigned char> is_basic(count, 0);
            for (const auto &column : basis_columns) {
                if (!column)
                    continue;
                is_basic[*column] = 1;
                if (*column >= candidate)
                    basic.push_back(*column);
            }
            std::vector<unsigned char> dependent(count, 0);
            for (std::size_t column = 0; column < count; ++column) {
                if (is_basic[column])
                    continue; // MATLAB sum propagates the deliberately inserted NaN.
                double sum = 0.0;
                for (std::size_t row = 0; row < constraint_rows; ++row)
                    sum += std::abs(tableau[row][column]);
                if (!std::isfinite(sum))
                    return stopped(StopReason::non_finite_arithmetic,
                                   "legacy Bulaev batch norm is nonfinite", counters);
                dependent[column] = sum < 1.0 + epsilon;
            }

            std::vector<std::size_t> order;
            order.reserve(count);
            for (const auto column : basic)
                order.push_back(column);
            for (std::size_t column = 0; column < count; ++column)
                if (!dependent[column] && !is_basic[column])
                    order.push_back(column);
                else if (is_basic[column] && column < candidate)
                    order.push_back(column);
            const auto unique = std::unique(order.begin(), order.end());
            if (unique != order.end())
                return stopped(StopReason::invalid_input, "legacy Bulaev batch order is malformed",
                               counters);
            return StepResult{std::move(order), true, basic.size(), count - order.size()};
        }

        if (entering == count)
            return stopped(StopReason::no_ratio_test_row,
                           "legacy simplex entering column is absent", counters);
        std::size_t leaving = constraint_rows;
        double minimum_ratio = std::numeric_limits<double>::infinity();
        for (std::size_t row = 0; row < constraint_rows; ++row) {
            const double coefficient = tableau[row][entering];
            if (coefficient < epsilon)
                continue; // MATLAB replaces these entries with NaN before the ratio test.
            const double ratio = tableau[row][candidate] / coefficient;
            if (!std::isfinite(ratio))
                return stopped(StopReason::non_finite_arithmetic,
                               "legacy simplex ratio is nonfinite", counters);
            if (ratio < minimum_ratio) {
                minimum_ratio = ratio;
                leaving = row;
            }
        }
        if (leaving == constraint_rows)
            return stopped(StopReason::no_ratio_test_row, "legacy simplex ratio test has no row",
                           counters);
        if (counters.pivots == limits.max_pivots)
            return stopped(StopReason::pivot_limit, "legacy simplex pivot budget exhausted",
                           counters);

        if (incremental_tableau) {
            // The completed adaptation uses the standard tableau pivot update.
            // It is algebraically equivalent to rebuilding B\M after replacing
            // one basis column, but costs O(rows * columns) instead of another
            // dense solve. The source-faithful legacy methods keep the LU path.
            const double pivot = tableau[leaving][entering];
            if (!std::isfinite(pivot) || pivot == 0.0)
                return stopped(StopReason::singular_basis, "legacy simplex pivot is singular",
                               counters);
            for (std::size_t column = 0; column < count; ++column)
                tableau[leaving][column] /= pivot;
            tableau[leaving][entering] = 1.0;
            for (std::size_t row = 0; row < tableau_rows; ++row) {
                if (row == leaving)
                    continue;
                const double factor = tableau[row][entering];
                if (factor == 0.0)
                    continue;
                for (std::size_t column = 0; column < count; ++column)
                    tableau[row][column] -= factor * tableau[leaving][column];
                tableau[row][entering] = 0.0;
            }
            if (!finite(tableau))
                return stopped(StopReason::non_finite_arithmetic,
                               "legacy simplex tableau update became nonfinite", counters);
        } else {
            for (std::size_t row = 0; row < tableau_rows; ++row)
                basis[row][leaving] = original[row][entering];
            auto solved = solve(basis, original);
            if (auto *failure = std::get_if<SolveFailure>(&solved)) {
                return stopped(*failure == SolveFailure::singular_basis
                                   ? StopReason::singular_basis
                                   : StopReason::non_finite_arithmetic,
                               *failure == SolveFailure::singular_basis
                                   ? "legacy simplex basis is singular"
                                   : "legacy simplex solve became nonfinite",
                               counters);
            }
            tableau = std::move(std::get<Dense>(std::move(solved)));
            if (!finite(tableau))
                return stopped(StopReason::non_finite_arithmetic,
                               "legacy simplex tableau solve is nonfinite", counters);
        }
        basis_columns[leaving] = entering;
        ++counters.pivots;
    }
}

void apply_order(Working &working, std::vector<std::size_t> &ids,
                 const std::vector<std::size_t> &order, bool *changed = nullptr) {
    Working reordered;
    std::vector<std::size_t> reordered_ids;
    reordered.reserve(order.size());
    reordered_ids.reserve(order.size());
    for (std::size_t position = 0; position < order.size(); ++position) {
        const auto index = order[position];
        if (changed && !*changed && working[index] != working[position])
            *changed = true;
        reordered.push_back(working[index]);
        reordered_ids.push_back(ids[index]);
    }
    working = std::move(reordered);
    ids = std::move(reordered_ids);
}

std::optional<Stopped> sort_by_normalized_linf(Working &working, std::vector<std::size_t> &ids) {
    if (working.size() < 2)
        return std::nullopt;
    const std::size_t dimension = working.front().size() - 1;
    std::vector<long double> low(dimension);
    std::vector<long double> high(dimension);
    for (std::size_t axis = 0; axis < dimension; ++axis) {
        low[axis] = high[axis] = static_cast<long double>(working.front()[axis]);
        for (std::size_t column = 1; column < working.size(); ++column) {
            low[axis] = std::min(low[axis], static_cast<long double>(working[column][axis]));
            high[axis] = std::max(high[axis], static_cast<long double>(working[column][axis]));
        }
        // The MATLAB division produces NaN on a constant coordinate. Its sort
        // then has no geometric ordering; retain the input order in that case.
        if (low[axis] == high[axis])
            return std::nullopt;
    }
    std::vector<long double> scores(working.size(), 0.0L);
    for (std::size_t column = 0; column < working.size(); ++column) {
        for (std::size_t axis = 0; axis < dimension; ++axis) {
            const long double center = (low[axis] + high[axis]) / 2.0L;
            const long double width = high[axis] - low[axis];
            const long double normalized =
                std::abs((static_cast<long double>(working[column][axis]) - center) / width);
            if (!std::isfinite(normalized))
                return Stopped{StopReason::non_finite_arithmetic,
                               "legacy L-infinity sort became nonfinite", 0, 0};
            scores[column] = std::max(scores[column], normalized);
        }
    }
    auto order = identity_order(working.size());
    std::stable_sort(order.begin(), order.end(), [&](std::size_t left, std::size_t right) {
        return scores[left] < scores[right];
    });
    apply_order(working, ids, order);
    return std::nullopt;
}

Outcome<Result> sequential(Working working, std::vector<std::size_t> ids, const Limits &limits,
                           Counters &counters, bool incremental_tableau = false) {
    std::size_t candidate = 0;
    while (candidate < working.size()) {
        auto step = simplex_step(working, candidate, false, incremental_tableau, limits, counters);
        if (auto *stop = std::get_if<Stopped>(&step))
            return std::move(*stop);
        auto &value = std::get<StepResult>(step);
        if (value.redundant) {
            ++counters.redundant_checks;
            apply_order(working, ids, value.order);
        } else {
            ++counters.vertex_checks;
            ++candidate;
        }
    }
    return Result{std::move(ids),         counters.simplex_calls,
                  counters.pivots,        counters.redundant_checks,
                  counters.vertex_checks, counters.batch_removals};
}

Outcome<Result> goranov(Working working, std::vector<std::size_t> ids, const Limits &limits,
                        Counters &counters) {
    // The standalone MATLAB drivers order points by normalized L-infinity
    // distance from the bounding-box center, then seed with d+1 columns.
    const std::size_t seed_count = std::min(working.size(), working.front().size());
    Working seeds(working.begin(), working.begin() + static_cast<std::ptrdiff_t>(seed_count));
    std::vector<std::size_t> seed_ids(ids.begin(),
                                      ids.begin() + static_cast<std::ptrdiff_t>(seed_count));
    Working remainder(working.begin() + static_cast<std::ptrdiff_t>(seed_count), working.end());
    std::vector<std::size_t> remainder_ids(ids.begin() + static_cast<std::ptrdiff_t>(seed_count),
                                           ids.end());
    while (!remainder.empty()) {
        Working combined{remainder.front()};
        std::vector<std::size_t> combined_ids{remainder_ids.front()};
        combined.insert(combined.end(), seeds.begin(), seeds.end());
        combined_ids.insert(combined_ids.end(), seed_ids.begin(), seed_ids.end());
        auto step = simplex_step(combined, 0, false, false, limits, counters);
        if (auto *stop = std::get_if<Stopped>(&step))
            return std::move(*stop);
        auto &value = std::get<StepResult>(step);
        if (value.redundant)
            ++counters.redundant_checks;
        else
            ++counters.vertex_checks;
        apply_order(combined, combined_ids, value.order);
        seeds = std::move(combined);
        seed_ids = std::move(combined_ids);
        remainder.erase(remainder.begin());
        remainder_ids.erase(remainder_ids.begin());
    }
    return sequential(std::move(seeds), std::move(seed_ids), limits, counters);
}

Outcome<Result> bulaev(Working working, std::vector<std::size_t> ids, const Limits &limits,
                       Counters &counters, bool incremental_tableau = false) {
    // The normalized 2017/2018 Simplex_Hull_mod.m variant appends a unit row
    // and uses sum(abs(N)) < 1 + eps. The 2019 pair drops that row but retains
    // a < eps threshold, which can stop making progress; it is not used here.
    std::size_t candidate = 0;
    while (candidate < working.size()) {
        auto step = simplex_step(working, candidate, true, incremental_tableau, limits, counters);
        if (auto *stop = std::get_if<Stopped>(&step))
            return std::move(*stop);
        auto &value = std::get<StepResult>(step);
        if (value.redundant) {
            ++counters.redundant_checks;
            counters.batch_removals += value.removed_columns;
            bool changed = true;
            apply_order(working, ids, value.order, &changed);
            if (!changed)
                return stopped(StopReason::no_forward_progress,
                               "legacy Bulaev batch made no forward progress", counters);
            candidate += value.basic_count;
        } else {
            ++counters.vertex_checks;
            ++candidate;
        }
    }
    return Result{std::move(ids),         counters.simplex_calls,
                  counters.pivots,        counters.redundant_checks,
                  counters.vertex_checks, counters.batch_removals};
}

Outcome<Result> kalev(Working working, std::vector<std::size_t> ids, std::span<const Vector> points,
                      const Limits &limits, Counters &counters) {
    // Bulaev's batch criterion is a fast proposal mechanism, but it deliberately
    // skips structural-basis columns and can therefore leave redundant points.
    // Apply the sequential test to all survivors so both skipped basis columns
    // and approximate vertex classifications get a second chance. Counters and
    // limits are shared so the result reports the full two-phase cost.
    auto first = bulaev(std::move(working), std::move(ids), limits, counters, true);
    if (auto *stop = std::get_if<Stopped>(&first))
        return std::move(*stop);
    auto &bulaev_result = std::get<Result>(first);
    Working survivors;
    survivors.reserve(bulaev_result.retained_indices.size());
    for (const auto id : bulaev_result.retained_indices) {
        Vector column(points[id].size() + 1, 1.0);
        std::copy(points[id].begin(), points[id].end(), column.begin());
        survivors.push_back(std::move(column));
    }
    return sequential(std::move(survivors), std::move(bulaev_result.retained_indices), limits,
                      counters, true);
}

Outcome<Result> run(std::span<const Vector> points, Method method, const Limits &limits) {
    if (points.empty())
        return Result{};
    const std::size_t dimension = points.front().size();
    if (dimension == 0 ||
        std::any_of(points.begin(), points.end(), [dimension](const Vector &point) {
            return point.size() != dimension || !finite(point);
        }))
        return Stopped{StopReason::invalid_input,
                       "legacy Shorikov points need one finite nonempty dimension", 0, 0};
    Working working;
    std::vector<std::size_t> ids;
    working.reserve(points.size());
    ids.reserve(points.size());
    for (std::size_t index = 0; index < points.size(); ++index) {
        Vector column(dimension + 1, 1.0);
        std::copy(points[index].begin(), points[index].end(), column.begin());
        working.push_back(std::move(column));
        ids.push_back(index);
    }
    Counters counters;
    if (method == Method::goranov || method == Method::bulaev || method == Method::kalev) {
        if (auto stop = sort_by_normalized_linf(working, ids))
            return *stop;
    }
    switch (method) {
    case Method::sequential:
        return sequential(std::move(working), std::move(ids), limits, counters);
    case Method::goranov:
        return goranov(std::move(working), std::move(ids), limits, counters);
    case Method::bulaev:
        return bulaev(std::move(working), std::move(ids), limits, counters);
    case Method::kalev:
        return kalev(std::move(working), std::move(ids), points, limits, counters);
    }
    return Stopped{StopReason::invalid_input, "unknown legacy Shorikov method", 0, 0};
}

} // namespace

Outcome<Result> reduce(std::span<const Vector> points, Method method, const Limits &limits) {
    return run(points, method, limits);
}

std::string_view source_id(Method method) {
    switch (method) {
    case Method::sequential:
        return sequential_source_id;
    case Method::goranov:
        return goranov_source_id;
    case Method::bulaev:
        return bulaev_source_id;
    case Method::kalev:
        return kalev_source_id;
    }
    return {};
}

} // namespace csl::geometry::legacy_shorikov
