#include <csl/adapters/lp/highs.hpp>
#include <csl/geometry/basis_reuse_reducer.hpp>
#include <csl/geometry/hull_reducer.hpp>
#include <csl/geometry/legacy_btulshor.hpp>
#include <csl/geometry/legacy_shorikov.hpp>
#include <csl/optimization/linear_program.hpp>
#include <csl/registry/provider.hpp>

#include "../src/geometry/exact_convex_combination.hpp"

#include <algorithm>
#include <array>
#include <atomic>
#include <bit>
#include <charconv>
#include <chrono>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <memory>
#include <numeric>
#include <optional>
#include <random>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <string_view>
#include <tuple>
#include <utility>
#include <variant>
#include <vector>

namespace {

using Clock = std::chrono::steady_clock;
using namespace csl;
using registry::HullReducerPort;
using registry::LPPort;

using PointKey = std::vector<std::uint64_t>;

struct Options {
    std::vector<std::size_t> dimensions{3, 4, 5, 6};
    std::size_t points{96};
    std::size_t repeats{3};
    std::size_t warmup{0};
    std::uint64_t timeout_ms{30000};
    bool epsilon_finish{false};
    double epsilon{1e-5};
    std::uint64_t seed{20261129};
    std::vector<std::string> families{"simplex", "cube",         "crosspolytope",
                                      "sphere",  "affine-slice", "ill-conditioned-simplex"};
    std::vector<std::string> orders{"shuffled"};
    std::vector<std::string> algorithms{"lp",
                                        "basis",
                                        "ordered",
                                        "a43",
                                        "a43-order",
                                        "a43-tie",
                                        "a44",
                                        "a44-paper",
                                        "grouped",
                                        "recursive",
                                        "btulshor",
                                        "legacy-shorikov",
                                        "legacy-goranov",
                                        "legacy-bulaev",
                                        "legacy-kalev"};
    std::string output_dir{"build/hull-reducer-benchmark"};
};

enum class AlgorithmKind {
    lp,
    basis,
    ordered,
    a43,
    a43_order,
    a43_tie,
    a44,
    a44_paper,
    grouped,
    recursive,
    btulshor,
    legacy_shorikov,
    legacy_goranov,
    legacy_bulaev,
    legacy_kalev
};

struct AlgorithmSpec {
    std::string short_name;
    std::string provider_id;
    AlgorithmKind kind;
};

const std::vector<AlgorithmSpec> &algorithm_specs() {
    static const std::vector<AlgorithmSpec> specs{
        {"lp", "csl.hull.lp-membership", AlgorithmKind::lp},
        {"basis", "csl.hull.phase-one-basis-bulk", AlgorithmKind::basis},
        {"ordered", "csl.hull.ordered-membership", AlgorithmKind::ordered},
        {"a43", "csl.hull.itis17.a43-certified-basis-reuse", AlgorithmKind::a43},
        {"a43-order", "csl.hull.itis17.a43-artificial-basis", AlgorithmKind::a43_order},
        {"a43-tie", "csl.hull.itis17.a43-largest-norm-tie", AlgorithmKind::a43_tie},
        {"a44", "csl.hull.itis17.a44-incremental-lp", AlgorithmKind::a44},
        {"a44-paper", "csl.hull.itis17.a44-paper-farthest-incremental-lp",
         AlgorithmKind::a44_paper},
        {"grouped", "csl.hull.grouped-membership", AlgorithmKind::grouped},
        {"recursive", "csl.hull.recursive-split-merge", AlgorithmKind::recursive},
        {"btulshor", "csl.geometry.legacy_btulshor.kpabep", AlgorithmKind::btulshor},
        {"legacy-shorikov",
         std::string(
             geometry::legacy_shorikov::source_id(geometry::legacy_shorikov::Method::sequential)),
         AlgorithmKind::legacy_shorikov},
        {"legacy-goranov",
         std::string(
             geometry::legacy_shorikov::source_id(geometry::legacy_shorikov::Method::goranov)),
         AlgorithmKind::legacy_goranov},
        {"legacy-bulaev",
         std::string(
             geometry::legacy_shorikov::source_id(geometry::legacy_shorikov::Method::bulaev)),
         AlgorithmKind::legacy_bulaev},
        {"legacy-kalev",
         std::string(
             geometry::legacy_shorikov::source_id(geometry::legacy_shorikov::Method::kalev)),
         AlgorithmKind::legacy_kalev},
    };
    return specs;
}

bool approximate_algorithm(std::string_view name) {
    return name == "btulshor" || name == "legacy-shorikov" || name == "legacy-goranov" ||
           name == "legacy-bulaev" || name == "legacy-kalev";
}

struct Dataset {
    std::string id;
    std::string family;
    std::string order;
    std::size_t dimension{};
    std::size_t seed{};
    std::vector<Vector> points;
    std::set<PointKey> expected_extreme_coordinates;
};

struct SolverCounters {
    std::atomic<std::uint64_t> calls{};
    std::atomic<std::uint64_t> rows{};
    std::atomic<std::uint64_t> columns{};
    std::atomic<std::uint64_t> iteration_reports{};
    std::atomic<std::uint64_t> simplex_iterations{};
    std::atomic<std::uint64_t> completed{};
    std::atomic<std::uint64_t> infeasible{};
    std::atomic<std::uint64_t> unsupported{};
    std::atomic<std::uint64_t> stopped{};
};

struct Quality {
    std::size_t retained_expected_unique{};
    std::size_t missing_extremes{};
    std::size_t extra_retained{};
    std::size_t duplicate_retained{};
    bool valid_indices{true};
    bool hull_preserved{};
    bool minimal{};
};

struct RunResult {
    std::string dataset;
    std::string family;
    std::string order;
    std::size_t dimension{};
    std::size_t seed{};
    std::size_t points{};
    std::size_t true_vertices{};
    std::string algorithm;
    std::string provider_id;
    std::size_t repetition{};
    double milliseconds{};
    bool timed_out{};
    std::string status;
    std::string diagnostic;
    std::size_t retained{};
    std::size_t removed{};
    Quality quality{};
    bool certificates_valid{};
    std::uint64_t reported_lp_calls{};
    std::uint64_t child_lp_calls{};
    std::uint64_t highs_calls{};
    std::uint64_t highs_rows{};
    std::uint64_t highs_columns{};
    std::uint64_t highs_iteration_reports{};
    std::uint64_t highs_simplex_iterations{};
    std::uint64_t phase_one_solves{};
    std::uint64_t phase_one_pivots{};
    std::uint64_t btulshor_modif_calls{};
    std::uint64_t btulshor_pivots{};
    std::uint64_t legacy_simplex_calls{};
    std::uint64_t legacy_pivots{};
    std::size_t legacy_batch_removals{};
    std::size_t feasible_attempts{};
    std::size_t infeasible_attempts{};
    std::size_t uncertain_attempts{};
    std::string native_status;
    std::size_t native_retained{};
    bool native_certificates_valid{};
    bool epsilon_finish_used{};
    std::size_t epsilon_removals{};
    std::size_t epsilon_uncertain{};
    std::uint64_t epsilon_lp_calls{};
    std::uint64_t epsilon_fallback_calls{};
    double native_ms{};
    double finish_ms{};
};

std::string trim(std::string value) {
    const auto first = value.find_first_not_of(" \t\r\n");
    if (first == std::string::npos)
        return {};
    const auto last = value.find_last_not_of(" \t\r\n");
    return value.substr(first, last - first + 1);
}

std::vector<std::string> split_list(const std::string &text) {
    std::vector<std::string> result;
    std::size_t begin = 0;
    for (;;) {
        const auto comma = text.find(',', begin);
        auto item = trim(
            text.substr(begin, comma == std::string::npos ? std::string::npos : comma - begin));
        if (!item.empty())
            result.push_back(std::move(item));
        if (comma == std::string::npos)
            break;
        begin = comma + 1;
    }
    return result;
}

std::size_t parse_size(const std::string &text, const std::string &option) {
    std::size_t value{};
    const auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), value);
    if (error != std::errc{} || end != text.data() + text.size())
        throw std::runtime_error("invalid value for " + option + ": " + text);
    return value;
}

std::uint64_t parse_u64(const std::string &text, const std::string &option) {
    std::uint64_t value{};
    const auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), value);
    if (error != std::errc{} || end != text.data() + text.size())
        throw std::runtime_error("invalid value for " + option + ": " + text);
    return value;
}

double parse_double(const std::string &text, const std::string &option) {
    double value{};
    const auto [end, error] =
        std::from_chars(text.data(), text.data() + text.size(), value, std::chars_format::general);
    if (error != std::errc{} || end != text.data() + text.size() || !std::isfinite(value))
        throw std::runtime_error("invalid value for " + option + ": " + text);
    return value;
}

std::vector<std::size_t> parse_dimensions(const std::string &text) {
    std::vector<std::size_t> result;
    for (const auto &item : split_list(text)) {
        const auto dimension = parse_size(item, "--dimensions");
        if (dimension < 3)
            throw std::runtime_error("benchmark dimensions must be at least 3");
        result.push_back(dimension);
    }
    if (result.empty())
        throw std::runtime_error("--dimensions must not be empty");
    return result;
}

void print_help() {
    std::cout
        << "Usage: hull_reducer_benchmark [options]\n"
        << "  --dimensions 3,4,5,6       Ambient dimensions (default: 3,4,5,6)\n"
        << "  --points 96                 Target point count per dataset\n"
        << "  --repeats 3                 Measured repetitions per algorithm/dataset\n"
        << "  --warmup 0                  Untimed warmup repetitions\n"
        << "  --timeout-ms 30000          Per-run deadline\n"
        << "  --epsilon-finish            Run a tolerance-based LP cleanup after each reducer\n"
        << "  --epsilon 1e-5              Absolute/relative tolerance for epsilon cleanup\n"
        << "  --seed 20261129             Master deterministic seed\n"
        << "  --families simplex,cube,crosspolytope,sphere,affine-slice,ill-conditioned-simplex\n"
        << "  --orders shuffled,vertices-first,vertices-last\n"
        << "  --algorithms lp,basis,ordered,a43,a43-order,a43-tie,a44,a44-paper,grouped,recursive,btulshor,legacy-shorikov,legacy-goranov,legacy-bulaev,legacy-kalev\n"
        << "  --output-dir PATH           Dataset and result directory\n"
        << "  --list                      List families and algorithms, then exit\n";
}

Options parse_options(int argc, char **argv) {
    Options options;
    for (int index = 1; index < argc; ++index) {
        const std::string argument = argv[index];
        const auto value = [&](const std::string &name) {
            if (index + 1 >= argc)
                throw std::runtime_error("missing value after " + name);
            return std::string{argv[++index]};
        };
        if (argument == "--help" || argument == "-h") {
            print_help();
            std::exit(0);
        } else if (argument == "--list") {
            std::cout << "Families:\n  simplex\n  cube\n  crosspolytope\n  sphere\n"
                         "  affine-slice\n  ill-conditioned-simplex\nAlgorithms:\n";
            for (const auto &spec : algorithm_specs())
                std::cout << "  " << spec.short_name << " -> " << spec.provider_id << '\n';
            std::exit(0);
        } else if (argument == "--dimensions") {
            options.dimensions = parse_dimensions(value(argument));
        } else if (argument == "--points") {
            options.points = parse_size(value(argument), argument);
        } else if (argument == "--repeats") {
            options.repeats = parse_size(value(argument), argument);
        } else if (argument == "--warmup") {
            options.warmup = parse_size(value(argument), argument);
        } else if (argument == "--timeout-ms") {
            options.timeout_ms = parse_u64(value(argument), argument);
        } else if (argument == "--epsilon-finish") {
            options.epsilon_finish = true;
        } else if (argument == "--epsilon") {
            options.epsilon = parse_double(value(argument), argument);
        } else if (argument == "--seed") {
            options.seed = parse_u64(value(argument), argument);
        } else if (argument == "--families") {
            options.families = split_list(value(argument));
        } else if (argument == "--orders") {
            options.orders = split_list(value(argument));
        } else if (argument == "--algorithms") {
            options.algorithms = split_list(value(argument));
        } else if (argument == "--output-dir") {
            options.output_dir = value(argument);
        } else {
            throw std::runtime_error("unknown option: " + argument);
        }
    }
    if (options.points < 8)
        throw std::runtime_error("--points must be at least 8");
    if (options.repeats == 0)
        throw std::runtime_error("--repeats must be positive");
    if (options.timeout_ms == 0)
        throw std::runtime_error("--timeout-ms must be positive");
    if (options.epsilon < 0.0)
        throw std::runtime_error("--epsilon must be nonnegative");
    if (options.families.empty())
        throw std::runtime_error("--families must not be empty");
    if (options.orders.empty())
        throw std::runtime_error("--orders must not be empty");
    if (options.algorithms.empty())
        throw std::runtime_error("--algorithms must not be empty");
    return options;
}

PointKey point_key(const Vector &point) {
    PointKey key;
    key.reserve(point.size());
    for (double coordinate : point) {
        if (coordinate == 0.0)
            coordinate = 0.0; // Canonicalize negative zero for coordinate-set comparisons.
        key.push_back(std::bit_cast<std::uint64_t>(coordinate));
    }
    return key;
}

std::uint64_t mix_seed(std::uint64_t value) {
    value += 0x9e3779b97f4a7c15ULL;
    value = (value ^ (value >> 30U)) * 0xbf58476d1ce4e5b9ULL;
    value = (value ^ (value >> 27U)) * 0x94d049bb133111ebULL;
    return value ^ (value >> 31U);
}

std::uint64_t text_hash(std::string_view text) {
    std::uint64_t hash = 1469598103934665603ULL;
    for (const unsigned char ch : text) {
        hash ^= ch;
        hash *= 1099511628211ULL;
    }
    return hash;
}

std::size_t next_power_of_two(std::size_t value) {
    std::size_t result = 1;
    while (result < value)
        result <<= 1U;
    return result;
}

Vector random_simplex_interior(std::size_t dimension, std::mt19937_64 &rng) {
    const auto denominator = next_power_of_two(4 * dimension + 4);
    for (;;) {
        Vector point(dimension, 0.0);
        std::size_t total = 0;
        for (std::size_t axis = 0; axis < dimension; ++axis) {
            const auto weight = static_cast<std::size_t>(rng() % 5);
            point[axis] = static_cast<double>(weight) / static_cast<double>(denominator);
            total += weight;
        }
        if (total == 0)
            point[0] = 1.0 / static_cast<double>(denominator);
        else if (total < denominator)
            return point;
    }
}

Vector standard_simplex_vertex(std::size_t dimension, std::optional<std::size_t> axis) {
    Vector point(dimension, 0.0);
    if (axis)
        point[axis.value()] = 1.0;
    return point;
}

Vector scaled(Vector point, double scale) {
    for (auto &coordinate : point)
        coordinate *= scale;
    return point;
}

Vector embed_affine_cube(const Vector &coordinates, std::size_t dimension) {
    const auto intrinsic = std::max<std::size_t>(2, dimension > 2 ? dimension - 2 : 2);
    Vector point(dimension, 0.0);
    double sum = 0.0;
    for (std::size_t axis = 0; axis < intrinsic; ++axis) {
        point[axis] = coordinates[axis];
        sum += coordinates[axis];
    }
    if (intrinsic < dimension)
        point[intrinsic] = sum;
    for (std::size_t axis = intrinsic + 1; axis < dimension; ++axis)
        point[axis] = static_cast<double>(axis + 1) / 4.0;
    return point;
}

Vector transform_near_simplex(const Vector &coordinates, double delta) {
    const double sum = std::accumulate(coordinates.begin(), coordinates.end(), 0.0);
    Vector point = coordinates;
    for (auto &coordinate : point)
        coordinate -= delta * sum;
    return point;
}

class DatasetBuilder {
  public:
    DatasetBuilder(std::size_t dimension, std::string family, std::string order, std::size_t seed)
        : dimension_(dimension), family_(std::move(family)), order_(std::move(order)), seed_(seed) {
    }

    void add_extreme(Vector point) { extremes_.push_back(std::move(point)); }
    void add_interior(Vector point) { interiors_.push_back(std::move(point)); }

    Dataset finish(std::size_t target, std::mt19937_64 &rng) const {
        const auto minimum = extremes_.size() + 8;
        target = std::max(target, minimum);
        auto interiors = interiors_;
        std::shuffle(interiors.begin(), interiors.end(), rng);
        const auto needed = target - extremes_.size();
        if (interiors.size() > needed)
            interiors.resize(needed);
        while (interiors.size() < needed) {
            const auto &source = (rng() & 1U) != 0 && !extremes_.empty() ? extremes_ : interiors_;
            if (source.empty())
                interiors.push_back(Vector(dimension_, 0.0));
            else
                interiors.push_back(source[rng() % source.size()]);
        }
        // Guarantee duplicate coverage in every family, including one repeated extreme
        // coordinate and one repeated non-extreme coordinate.
        interiors.back() = interiors.front();
        interiors[interiors.size() - 2] = extremes_.front();

        Dataset dataset;
        dataset.family = family_;
        dataset.order = order_;
        dataset.dimension = dimension_;
        dataset.seed = seed_;
        dataset.id = "d" + std::to_string(dimension_) + "-" + family_ + "-" + order_ + "-n" +
                     std::to_string(target) + "-s" + std::to_string(seed_);
        dataset.points.reserve(target);
        auto append = [&](const std::vector<Vector> &points) {
            dataset.points.insert(dataset.points.end(), points.begin(), points.end());
        };
        if (order_ == "vertices-first") {
            append(extremes_);
            append(interiors);
        } else if (order_ == "vertices-last") {
            append(interiors);
            append(extremes_);
        } else {
            append(extremes_);
            append(interiors);
            std::shuffle(dataset.points.begin(), dataset.points.end(), rng);
        }
        for (const auto &point : extremes_)
            dataset.expected_extreme_coordinates.insert(point_key(point));
        return dataset;
    }

  private:
    std::size_t dimension_;
    std::string family_;
    std::string order_;
    std::size_t seed_;
    std::vector<Vector> extremes_;
    std::vector<Vector> interiors_;
};

Dataset make_dataset(const std::string &family, std::size_t dimension, const std::string &order,
                     std::size_t target, std::size_t seed) {
    std::mt19937_64 rng(seed);
    DatasetBuilder builder(dimension, family, order, seed);
    if (family == "simplex") {
        builder.add_extreme(standard_simplex_vertex(dimension, std::nullopt));
        for (std::size_t axis = 0; axis < dimension; ++axis)
            builder.add_extreme(standard_simplex_vertex(dimension, axis));
        for (std::size_t left = 0; left < dimension; ++left) {
            for (std::size_t right = left + 1; right < dimension; ++right) {
                Vector midpoint(dimension, 0.0);
                midpoint[left] = 0.5;
                midpoint[right] = 0.5;
                builder.add_interior(std::move(midpoint));
            }
            for (double scale : {0.25, 0.5, 0.75})
                builder.add_interior(scaled(standard_simplex_vertex(dimension, left), scale));
        }
        for (std::size_t index = 0; index < target * 2; ++index)
            builder.add_interior(random_simplex_interior(dimension, rng));
    } else if (family == "cube") {
        const auto corners = std::size_t{1} << dimension;
        for (std::size_t mask = 0; mask < corners; ++mask) {
            Vector point(dimension);
            for (std::size_t axis = 0; axis < dimension; ++axis)
                point[axis] = (mask & (std::size_t{1} << axis)) != 0 ? 1.0 : 0.0;
            builder.add_extreme(std::move(point));
        }
        builder.add_interior(Vector(dimension, 0.5));
        for (std::size_t axis = 0; axis < dimension; ++axis) {
            for (double side : {0.0, 1.0}) {
                Vector point(dimension, 0.5);
                point[axis] = side;
                builder.add_interior(std::move(point));
            }
        }
        constexpr std::array<double, 5> grid{0.0, 0.25, 0.5, 0.75, 1.0};
        for (std::size_t index = 0; index < target * 8; ++index) {
            Vector point(dimension);
            bool corner = true;
            for (std::size_t axis = 0; axis < dimension; ++axis) {
                point[axis] = grid[rng() % grid.size()];
                corner = corner && (point[axis] == 0.0 || point[axis] == 1.0);
            }
            if (!corner)
                builder.add_interior(std::move(point));
        }
    } else if (family == "crosspolytope") {
        for (std::size_t axis = 0; axis < dimension; ++axis) {
            Vector positive = standard_simplex_vertex(dimension, axis);
            Vector negative = positive;
            negative[axis] = -1.0;
            builder.add_extreme(positive);
            builder.add_extreme(std::move(negative));
        }
        builder.add_interior(Vector(dimension, 0.0));
        for (std::size_t left = 0; left < dimension; ++left) {
            for (double scale : {0.25, 0.5, 0.75}) {
                Vector positive = scaled(standard_simplex_vertex(dimension, left), scale);
                Vector negative = positive;
                negative[left] = -negative[left];
                builder.add_interior(std::move(positive));
                builder.add_interior(std::move(negative));
            }
            for (std::size_t right = left + 1; right < dimension; ++right) {
                for (double sign : {-1.0, 1.0}) {
                    Vector point(dimension, 0.0);
                    point[left] = 0.5;
                    point[right] = sign * 0.5;
                    builder.add_interior(std::move(point));
                }
            }
        }
        for (std::size_t index = 0; index < target * 2; ++index) {
            const auto count = std::min<std::size_t>(2 * dimension, 2 + rng() % 3);
            std::set<std::size_t> selected;
            while (selected.size() < count)
                selected.insert(rng() % (2 * dimension));
            std::vector<std::size_t> ids(selected.begin(), selected.end());
            const auto denominator = next_power_of_two(4 * count + 4);
            Vector point(dimension, 0.0);
            std::size_t total = 0;
            for (auto id : ids) {
                const auto weight = 1 + rng() % 4;
                total += weight;
                const auto axis = id % dimension;
                point[axis] += (id < dimension ? 1.0 : -1.0) * static_cast<double>(weight) /
                               static_cast<double>(denominator);
            }
            if (total < denominator)
                builder.add_interior(std::move(point));
        }
    } else if (family == "sphere") {
        auto shell_count = std::max<std::size_t>(2 * dimension + 8, target / 3);
        shell_count += shell_count % 2U;
        std::normal_distribution<double> normal(0.0, 1.0);
        std::set<PointKey> seen;
        std::vector<Vector> shell;
        while (seen.size() < shell_count) {
            Vector point(dimension);
            double squared_norm = 0.0;
            for (auto &coordinate : point) {
                coordinate = normal(rng);
                squared_norm += coordinate * coordinate;
            }
            const double norm = std::sqrt(squared_norm);
            if (!(norm > 0.0) || !std::isfinite(norm))
                continue;
            for (auto &coordinate : point)
                coordinate /= norm;
            Vector opposite = scaled(point, -1.0);
            if (!seen.contains(point_key(point)) && !seen.contains(point_key(opposite))) {
                builder.add_extreme(point);
                builder.add_extreme(opposite);
                shell.push_back(std::move(point));
                shell.push_back(std::move(opposite));
                seen.insert(point_key(shell[shell.size() - 2]));
                seen.insert(point_key(shell.back()));
            }
        }
        // The origin is the exact midpoint of every antipodal pair. Scaling a shell
        // vertex by a power of two is exact, so these points are certified non-extreme
        // coordinates on source-point segments rather than merely points inside the ball.
        builder.add_interior(Vector(dimension, 0.0));
        constexpr std::array<double, 3> scales{0.125, 0.25, 0.5};
        for (std::size_t index = 0; index < target * 2; ++index)
            builder.add_interior(
                scaled(shell[rng() % shell.size()], scales[rng() % scales.size()]));
    } else if (family == "affine-slice") {
        const auto intrinsic = std::max<std::size_t>(2, dimension > 2 ? dimension - 2 : 2);
        const auto corners = std::size_t{1} << intrinsic;
        for (std::size_t mask = 0; mask < corners; ++mask) {
            Vector coordinates(intrinsic);
            for (std::size_t axis = 0; axis < intrinsic; ++axis)
                coordinates[axis] = (mask & (std::size_t{1} << axis)) != 0 ? 1.0 : 0.0;
            builder.add_extreme(embed_affine_cube(coordinates, dimension));
        }
        constexpr std::array<double, 5> grid{0.0, 0.25, 0.5, 0.75, 1.0};
        for (std::size_t index = 0; index < target * 8; ++index) {
            Vector coordinates(intrinsic);
            bool corner = true;
            for (std::size_t axis = 0; axis < intrinsic; ++axis) {
                coordinates[axis] = grid[rng() % grid.size()];
                corner = corner && (coordinates[axis] == 0.0 || coordinates[axis] == 1.0);
            }
            if (!corner)
                builder.add_interior(embed_affine_cube(coordinates, dimension));
        }
    } else if (family == "ill-conditioned-simplex") {
        constexpr double delta = 0x1p-20;
        builder.add_extreme(
            transform_near_simplex(standard_simplex_vertex(dimension, std::nullopt), delta));
        for (std::size_t axis = 0; axis < dimension; ++axis)
            builder.add_extreme(
                transform_near_simplex(standard_simplex_vertex(dimension, axis), delta));
        for (std::size_t left = 0; left < dimension; ++left) {
            Vector coordinates(dimension, 0.0);
            coordinates[left] = 0.5;
            builder.add_interior(transform_near_simplex(coordinates, delta));
            for (std::size_t right = left + 1; right < dimension; ++right) {
                coordinates[right] = 0.5;
                builder.add_interior(transform_near_simplex(coordinates, delta));
                coordinates[right] = 0.0;
            }
        }
        for (std::size_t index = 0; index < target * 2; ++index)
            builder.add_interior(
                transform_near_simplex(random_simplex_interior(dimension, rng), delta));
    } else {
        throw std::runtime_error("unknown family: " + family);
    }
    return builder.finish(target, rng);
}

std::vector<Dataset> make_datasets(const Options &options) {
    const std::set<std::string> known_families{
        "simplex", "cube", "crosspolytope", "sphere", "affine-slice", "ill-conditioned-simplex"};
    const std::set<std::string> known_orders{"shuffled", "vertices-first", "vertices-last"};
    for (const auto &family : options.families)
        if (!known_families.contains(family))
            throw std::runtime_error("unknown family: " + family);
    for (const auto &order : options.orders)
        if (!known_orders.contains(order))
            throw std::runtime_error("unknown order: " + order);

    std::vector<Dataset> datasets;
    for (const auto dimension : options.dimensions) {
        for (const auto &family : options.families) {
            for (const auto &order : options.orders) {
                // Geometry is identical across input orders; only the final permutation differs.
                const auto seed = mix_seed(options.seed ^ text_hash(family) ^
                                           (static_cast<std::uint64_t>(dimension) << 32U));
                datasets.push_back(make_dataset(family, dimension, order, options.points, seed));
            }
        }
    }
    return datasets;
}

std::vector<AlgorithmSpec> selected_algorithms(const Options &options) {
    std::vector<AlgorithmSpec> result;
    for (const auto &name : options.algorithms) {
        const auto found =
            std::find_if(algorithm_specs().begin(), algorithm_specs().end(),
                         [&](const AlgorithmSpec &spec) { return spec.short_name == name; });
        if (found == algorithm_specs().end())
            throw std::runtime_error("unknown algorithm: " + name);
        result.push_back(*found);
    }
    return result;
}

registry::Registration<LPPort> accepted_highs() {
    auto made = adapters::lp::make_highs_registration({});
    if (const auto *diagnostics = std::get_if<Diagnostics>(&made))
        throw std::runtime_error("HiGHS registration failed: " + diagnostics->front().explanation);
    return std::get<registry::Registration<LPPort>>(std::move(made));
}

LinearProgram seed_program() {
    auto made = optimization::make_linear_program(
        {{{"hull-reducer-benchmark"}, {"lp-seed"}}, {}, 0.0, {0, 0, {0}, {}, {}}, {}, {}});
    if (const auto *diagnostics = std::get_if<Diagnostics>(&made))
        throw std::runtime_error("could not create LP seed: " + diagnostics->front().explanation);
    return std::get<LinearProgram>(std::move(made));
}

void accumulate_iteration_markers(std::string_view diagnostics, SolverCounters &counters) {
    constexpr std::string_view marker = "native.simplex_iterations=";
    std::size_t position = 0;
    while ((position = diagnostics.find(marker, position)) != std::string_view::npos) {
        position += marker.size();
        std::uint64_t value{};
        const auto [end, error] = std::from_chars(diagnostics.data() + position,
                                                  diagnostics.data() + diagnostics.size(), value);
        if (error == std::errc{} && end != diagnostics.data() + position) {
            counters.iteration_reports.fetch_add(1, std::memory_order_relaxed);
            counters.simplex_iterations.fetch_add(value, std::memory_order_relaxed);
        }
        position = end == diagnostics.data() + position
                       ? position + 1
                       : static_cast<std::size_t>(end - diagnostics.data());
    }
}

class CountingLPWorkspace final : public LPWorkspace {
  public:
    CountingLPWorkspace(std::unique_ptr<LPWorkspace> inner,
                        std::shared_ptr<SolverCounters> counters)
        : inner_(std::move(inner)), counters_(std::move(counters)) {}

  protected:
    ProgramOutcome do_solve(const LinearProgram &program,
                            const ExecutionContext &context) override {
        counters_->calls.fetch_add(1, std::memory_order_relaxed);
        counters_->rows.fetch_add(program.rows().size(), std::memory_order_relaxed);
        counters_->columns.fetch_add(program.variables().size(), std::memory_order_relaxed);
        auto outcome = inner_->solve(program, context);
        if (const auto *result = std::get_if<ProgramResult>(&outcome)) {
            accumulate_iteration_markers(result->raw_diagnostics, *counters_);
            if (result->termination == Termination::completed) {
                counters_->completed.fetch_add(1, std::memory_order_relaxed);
                if (result->outcome.value == MathematicalOutcome::infeasible)
                    counters_->infeasible.fetch_add(1, std::memory_order_relaxed);
            } else if (std::holds_alternative<Unsupported>(outcome)) {
                counters_->unsupported.fetch_add(1, std::memory_order_relaxed);
            } else {
                counters_->stopped.fetch_add(1, std::memory_order_relaxed);
            }
        } else {
            counters_->unsupported.fetch_add(1, std::memory_order_relaxed);
        }
        return outcome;
    }

  private:
    std::unique_ptr<LPWorkspace> inner_;
    std::shared_ptr<SolverCounters> counters_;
};

registry::Registration<LPPort> instrument_highs(registry::Registration<LPPort> registration,
                                                std::shared_ptr<SolverCounters> counters) {
    auto factory = std::move(registration.factory);
    registration.factory = [counters = std::move(counters),
                            factory = std::move(factory)](const LinearProgram &program) {
        return std::make_unique<CountingLPWorkspace>(factory(program), counters);
    };
    return registration;
}

registry::Registration<HullReducerPort>
make_registration(const AlgorithmSpec &spec, const registry::Registration<LPPort> &highs) {
    using namespace csl::geometry;
    switch (spec.kind) {
    case AlgorithmKind::lp:
        return make_lp_hull_reducer_registration();
    case AlgorithmKind::basis:
        // Use the built-in phase-I provider so this benchmark exercises basis reuse itself.
        // Injecting HiGHS here is supported by the API but falls back because HiGHS does not
        // expose phase_one::DiagnosticsView.
        return make_basis_reuse_hull_reducer_registration();
    case AlgorithmKind::ordered:
        return make_ordered_hull_reducer_registration();
    case AlgorithmKind::a43:
        return make_itis17_a43_hull_reducer_registration();
    case AlgorithmKind::a43_order:
        return make_itis17_a43_paper_hull_reducer_registration(A43PivotRule::phase_one_order);
    case AlgorithmKind::a43_tie:
        return make_itis17_a43_paper_hull_reducer_registration(A43PivotRule::largest_norm_tie);
    case AlgorithmKind::a44:
        return make_itis17_a44_hull_reducer_registration();
    case AlgorithmKind::a44_paper:
        return make_itis17_a44_paper_hull_reducer_registration();
    case AlgorithmKind::grouped:
        return make_grouped_hull_reducer_registration();
    case AlgorithmKind::recursive:
        return make_recursive_hull_reducer_registration(highs);
    case AlgorithmKind::btulshor:
        throw std::logic_error("BTULSHOR does not use HullReducerPort");
    case AlgorithmKind::legacy_shorikov:
    case AlgorithmKind::legacy_goranov:
    case AlgorithmKind::legacy_bulaev:
    case AlgorithmKind::legacy_kalev:
        throw std::logic_error("legacy Shorikov methods do not use HullReducerPort");
    }
    throw std::logic_error("unhandled algorithm kind");
}

Quality evaluate_quality(const Dataset &dataset, const std::vector<std::size_t> &retained) {
    Quality quality;
    std::set<PointKey> retained_coordinates;
    for (const auto index : retained) {
        if (index >= dataset.points.size()) {
            quality.valid_indices = false;
            continue;
        }
        const auto key = point_key(dataset.points[index]);
        if (!retained_coordinates.insert(key).second) {
            ++quality.duplicate_retained;
            continue;
        }
        if (dataset.expected_extreme_coordinates.contains(key))
            ++quality.retained_expected_unique;
        else
            ++quality.extra_retained;
    }
    quality.missing_extremes =
        dataset.expected_extreme_coordinates.size() - quality.retained_expected_unique;
    quality.hull_preserved = quality.valid_indices && quality.missing_extremes == 0;
    quality.minimal = quality.hull_preserved && quality.extra_retained == 0 &&
                      quality.duplicate_retained == 0 &&
                      retained_coordinates.size() == dataset.expected_extreme_coordinates.size();
    return quality;
}

bool validate_reduction(const geometry::PointCloud &cloud,
                        const geometry::HullReduction &reduction) {
    const auto count = cloud.points.size();
    std::vector<unsigned char> accounted(count, 0);
    std::vector<std::size_t> removal_position(count, count);
    for (const auto index : reduction.retained) {
        if (index >= count || accounted[index] != 0)
            return false;
        accounted[index] = 1;
    }
    for (std::size_t position = 0; position < reduction.removed.size(); ++position) {
        const auto &certificate = reduction.removed[position];
        if (certificate.removed >= count || accounted[certificate.removed] != 0)
            return false;
        accounted[certificate.removed] = 2;
        removal_position[certificate.removed] = position;
    }
    for (std::size_t position = 0; position < reduction.removed.size(); ++position) {
        const auto &certificate = reduction.removed[position];
        if (!geometry::detail::exact_convex_combination(cloud, certificate.removed,
                                                        certificate.combination))
            return false;
        for (const auto &term : certificate.combination) {
            if (term.point >= count || term.point == certificate.removed)
                return false;
            if (term.weight == 0.0)
                continue;
            if (accounted[term.point] == 2 && removal_position[term.point] <= position)
                return false;
        }
    }
    return std::all_of(accounted.begin(), accounted.end(),
                       [](unsigned char state) { return state != 0; });
}

RunResult base_result(const Dataset &dataset, const AlgorithmSpec &spec, std::size_t repetition) {
    RunResult result;
    result.dataset = dataset.id;
    result.family = dataset.family;
    result.order = dataset.order;
    result.dimension = dataset.dimension;
    result.seed = dataset.seed;
    result.points = dataset.points.size();
    result.true_vertices = dataset.expected_extreme_coordinates.size();
    result.algorithm = spec.short_name;
    result.provider_id = spec.provider_id;
    result.repetition = repetition;
    return result;
}

std::optional<Interval> epsilon_interval(double target, double epsilon) {
    const long double tolerance =
        static_cast<long double>(epsilon) * (1.0L + std::abs(static_cast<long double>(target)));
    const long double lower = static_cast<long double>(target) - tolerance;
    const long double upper = static_cast<long double>(target) + tolerance;
    const auto maximum = std::numeric_limits<double>::max();
    if (lower > static_cast<long double>(maximum) || upper < -static_cast<long double>(maximum))
        return {};
    return Interval{
        lower < -static_cast<long double>(maximum) ? -maximum : static_cast<double>(lower),
        upper > static_cast<long double>(maximum) ? maximum : static_cast<double>(upper)};
}

std::optional<LinearProgram> epsilon_membership_program(const geometry::PointCloud &cloud,
                                                        const std::vector<std::size_t> &support,
                                                        std::size_t candidate, double epsilon) {
    if (candidate >= cloud.points.size() || support.empty())
        return {};
    const auto dimension = cloud.points[candidate].size();
    if (dimension == std::numeric_limits<std::size_t>::max())
        return {};
    const auto rows = dimension + 1;
    const auto count = support.size();
    if (rows == std::numeric_limits<std::size_t>::max() ||
        count > std::numeric_limits<std::size_t>::max() / rows)
        return {};
    SparseMatrix matrix{rows, count, {}, {}, {}};
    matrix.row_offsets.reserve(rows + 1);
    matrix.column_indices.reserve(rows * count);
    matrix.values.reserve(rows * count);
    matrix.row_offsets.push_back(0);
    for (std::size_t row = 0; row < dimension; ++row) {
        for (std::size_t column = 0; column < count; ++column) {
            if (support[column] >= cloud.points.size() ||
                cloud.points[support[column]].size() != dimension)
                return {};
            matrix.column_indices.push_back(column);
            matrix.values.push_back(cloud.points[support[column]][row]);
        }
        matrix.row_offsets.push_back(matrix.values.size());
    }
    for (std::size_t column = 0; column < count; ++column) {
        matrix.column_indices.push_back(column);
        matrix.values.push_back(1.0);
    }
    matrix.row_offsets.push_back(matrix.values.size());
    std::vector<Interval> row_intervals;
    row_intervals.reserve(rows);
    for (const double coordinate : cloud.points[candidate]) {
        auto interval = epsilon_interval(coordinate, epsilon);
        if (!interval)
            return {};
        row_intervals.push_back(std::move(*interval));
    }
    auto sum_interval = epsilon_interval(1.0, epsilon);
    if (!sum_interval)
        return {};
    row_intervals.push_back(std::move(*sum_interval));
    LinearProgramInput input{
        {cloud.problem, {"hull-reducer-benchmark-epsilon-" + std::to_string(candidate)}},
        Vector(count, 0.0),
        0.0,
        std::move(matrix),
        std::vector<Interval>(count, Interval{-epsilon, std::nullopt}),
        std::move(row_intervals)};
    auto created = optimization::make_linear_program(input);
    if (const auto *program = std::get_if<LinearProgram>(&created))
        return *program;
    return std::nullopt;
}

bool approximate_barycentric_witness(const geometry::PointCloud &cloud,
                                     const std::vector<std::size_t> &support, std::size_t candidate,
                                     const Vector &weights, double epsilon) {
    if (weights.size() != support.size())
        return false;
    const long double tolerance = static_cast<long double>(epsilon);
    const long double roundoff =
        64.0L * static_cast<long double>(std::numeric_limits<double>::epsilon());
    long double total = 0.0L;
    for (const double weight : weights) {
        if (!std::isfinite(weight) || static_cast<long double>(weight) < -tolerance - roundoff)
            return false;
        total += static_cast<long double>(weight);
    }
    if (std::abs(total - 1.0L) > 2.0L * tolerance + roundoff * (1.0L + std::abs(total)))
        return false;
    const auto &target = cloud.points[candidate];
    for (std::size_t axis = 0; axis < target.size(); ++axis) {
        long double reconstructed = 0.0L;
        for (std::size_t index = 0; index < support.size(); ++index)
            reconstructed += static_cast<long double>(weights[index]) *
                             static_cast<long double>(cloud.points[support[index]][axis]);
        const long double original = static_cast<long double>(target[axis]);
        const long double scale = 1.0L + std::abs(original) + std::abs(reconstructed);
        const long double limit = tolerance * (1.0L + std::abs(original)) + roundoff * scale;
        if (!std::isfinite(reconstructed) || std::abs(reconstructed - original) > limit)
            return false;
    }
    return true;
}

struct EpsilonFinishResult {
    std::vector<std::size_t> retained;
    std::size_t removals{};
    std::size_t uncertain{};
    std::uint64_t lp_calls{};
    std::uint64_t fallback_calls{};
    double milliseconds{};
    bool stopped{};
};

EpsilonFinishResult epsilon_finish(const geometry::PointCloud &cloud,
                                   const std::vector<std::size_t> &retained, LPWorkspace &lp,
                                   const ExecutionContext &context, double epsilon, bool relaxed) {
    EpsilonFinishResult result;
    result.retained = retained;
    const auto started = Clock::now();
    if (result.retained.size() <= 1) {
        result.milliseconds =
            std::chrono::duration<double, std::milli>(Clock::now() - started).count();
        return result;
    }
    // Under exact membership, one pass suffices because later supports only
    // shrink. Repeat after numerical deletions so a transient failed query gets
    // another chance; every productive pass removes at least one point.
    for (;;) {
        std::size_t pass_removals = 0;
        std::size_t position = 0;
        while (position < result.retained.size()) {
            if (context.deadline && Clock::now() >= *context.deadline) {
                result.stopped = true;
                break;
            }
            const auto candidate = result.retained[position];
            std::vector<std::size_t> support;
            support.reserve(result.retained.size() - 1);
            for (const auto index : result.retained)
                if (index != candidate)
                    support.push_back(index);
            // -1 = undecided, 0 = retain, 1 = remove.
            const auto attempt = [&]() {
                auto program =
                    epsilon_membership_program(cloud, support, candidate, relaxed ? epsilon : 0.0);
                if (!program)
                    return -1;
                ++result.lp_calls;
                auto outcome = lp.solve(*program, context);
                const auto *solved = std::get_if<ProgramResult>(&outcome);
                if (solved && solved->termination == Termination::completed &&
                    solved->outcome.subject == program->identity() &&
                    solved->outcome.value == MathematicalOutcome::infeasible)
                    return 0;
                if (solved && solved->termination == Termination::completed &&
                    solved->outcome.subject == program->identity() &&
                    solved->outcome.value == MathematicalOutcome::optimal && solved->primal &&
                    approximate_barycentric_witness(cloud, support, candidate, *solved->primal,
                                                    epsilon))
                    return 1;
                return -1;
            };
            const int decision = attempt();
            if (decision == 0) {
                ++position;
            } else if (decision == 1) {
                result.retained.erase(result.retained.begin() +
                                      static_cast<std::ptrdiff_t>(position));
                ++pass_removals;
            } else {
                ++result.uncertain;
                ++position;
            }
        }
        if (result.stopped || pass_removals == 0)
            break;
    }
    result.removals = retained.size() - result.retained.size();
    result.milliseconds = std::chrono::duration<double, std::milli>(Clock::now() - started).count();
    return result;
}

void apply_epsilon_finish(RunResult &result, const Dataset &dataset,
                          const geometry::PointCloud &cloud,
                          const std::vector<std::size_t> &retained, LPWorkspace &lp,
                          const ExecutionContext &context, const Options &options,
                          const std::shared_ptr<SolverCounters> &counters = {}) {
    result.native_status = result.status;
    result.native_retained = result.retained;
    result.native_certificates_valid = result.certificates_valid;
    result.native_ms = result.milliseconds;
    if (!options.epsilon_finish || result.timed_out || !result.quality.hull_preserved)
        return;
    if (result.quality.minimal) {
        // Preserve an unresolved native status for diagnostics, but the final
        // benchmark outcome is complete when ground truth confirms minimality.
        if (result.status == "incomplete")
            result.status = "complete-epsilon";
        return;
    }

    result.epsilon_finish_used = true;
    auto finish = epsilon_finish(cloud, retained, lp, context, options.epsilon, true);
    const auto relaxed_quality = evaluate_quality(dataset, finish.retained);
    if (!finish.stopped && relaxed_quality.hull_preserved && !relaxed_quality.minimal) {
        // Restart from the native retained set with exact equality rows. This
        // avoids relying on interior points that the relaxed pass may already
        // have removed. A tolerance-induced vertex loss is deliberately not
        // hidden by this robustness fallback.
        auto exact = epsilon_finish(cloud, retained, lp, context, options.epsilon, false);
        finish.milliseconds += exact.milliseconds;
        finish.lp_calls += exact.lp_calls;
        finish.fallback_calls += exact.lp_calls;
        finish.stopped = finish.stopped || exact.stopped;
        const auto exact_quality = evaluate_quality(dataset, exact.retained);
        if (exact_quality.hull_preserved && exact_quality.minimal) {
            finish.retained = std::move(exact.retained);
            finish.removals = retained.size() - finish.retained.size();
            finish.uncertain = exact.uncertain;
            finish.stopped = exact.stopped;
        }
    }
    result.finish_ms = finish.milliseconds;
    result.milliseconds = result.native_ms + finish.milliseconds;
    result.epsilon_removals = finish.removals;
    result.epsilon_uncertain = finish.uncertain;
    result.epsilon_lp_calls = finish.lp_calls;
    result.epsilon_fallback_calls = finish.fallback_calls;
    result.retained = finish.retained.size();
    result.removed = cloud.points.size() - result.retained;
    result.quality = evaluate_quality(dataset, finish.retained);
    result.timed_out = result.timed_out || finish.stopped;
    result.status = finish.stopped
                        ? "stopped-epsilon"
                        : (finish.uncertain == 0 ? "complete-epsilon" : "incomplete-epsilon");
    if (counters) {
        result.highs_calls = counters->calls.load(std::memory_order_relaxed);
        result.highs_rows = counters->rows.load(std::memory_order_relaxed);
        result.highs_columns = counters->columns.load(std::memory_order_relaxed);
        result.highs_iteration_reports =
            counters->iteration_reports.load(std::memory_order_relaxed);
        result.highs_simplex_iterations =
            counters->simplex_iterations.load(std::memory_order_relaxed);
    }
}

RunResult run_hull_algorithm(const Dataset &dataset, const AlgorithmSpec &spec,
                             const registry::Registration<LPPort> &base_highs,
                             const Options &options, std::size_t repetition) {
    auto result = base_result(dataset, spec, repetition);
    try {
        auto counters = std::make_shared<SolverCounters>();
        auto highs = instrument_highs(base_highs, counters);
        registry::Registry<HullReducerPort> reducers;
        auto registration = make_registration(spec, highs);
        if (const auto rejection = reducers.add(std::move(registration)))
            throw std::runtime_error(rejection->diagnostics.front().explanation);
        const geometry::PointCloud cloud{{dataset.id}, dataset.points};
        auto prepared_result = registry::prepare_pipeline(registry::select(
            reducers, registry::Method{ModuleId{spec.provider_id}, std::nullopt}, cloud));
        if (const auto *rejection = std::get_if<registry::Rejection>(&prepared_result))
            throw std::runtime_error(rejection->diagnostics.front().explanation);
        auto prepared =
            std::get<registry::PreparedPipeline<HullReducerPort>>(std::move(prepared_result));
        auto workspaces = prepared.create();
        auto lp = highs.factory(seed_program());
        ExecutionContext context;
        context.resources = std::make_shared<const ResourcePolicy>(ResourcePolicy{1, 1, 1, {}});
        context.deadline = Clock::now() + std::chrono::milliseconds(options.timeout_ms);
        context.run_id = dataset.id + "/" + spec.short_name + "/" + std::to_string(repetition);
        const auto started = Clock::now();
        auto outcome = std::get<0>(workspaces)->run_with(context, *lp);
        result.milliseconds =
            std::chrono::duration<double, std::milli>(Clock::now() - started).count();
        result.timed_out = Clock::now() >= *context.deadline;
        result.highs_calls = counters->calls.load(std::memory_order_relaxed);
        result.highs_rows = counters->rows.load(std::memory_order_relaxed);
        result.highs_columns = counters->columns.load(std::memory_order_relaxed);
        result.highs_iteration_reports =
            counters->iteration_reports.load(std::memory_order_relaxed);
        result.highs_simplex_iterations =
            counters->simplex_iterations.load(std::memory_order_relaxed);
        if (const auto *diagnostics = std::get_if<Diagnostics>(&outcome)) {
            result.status = "diagnostics";
            result.diagnostic =
                diagnostics->empty() ? "empty diagnostics" : diagnostics->front().explanation;
            result.quality = evaluate_quality(dataset, {});
            result.native_status = result.status;
            result.native_retained = result.retained;
            result.native_certificates_valid = result.certificates_valid;
            result.native_ms = result.milliseconds;
            return result;
        }
        auto reduction = std::get<geometry::HullReduction>(std::move(outcome));
        result.status =
            reduction.status == geometry::ReductionStatus::complete ? "complete" : "incomplete";
        result.retained = reduction.retained.size();
        result.removed = reduction.removed.size();
        result.quality = evaluate_quality(dataset, reduction.retained);
        result.certificates_valid = validate_reduction(cloud, reduction);
        result.reported_lp_calls = reduction.lp_calls;
        result.child_lp_calls = reduction.child_lp_invocations_total;
        if (reduction.basis_reuse) {
            result.phase_one_solves = reduction.basis_reuse->basis_solves;
            result.phase_one_pivots = reduction.basis_reuse->pivots;
        }
        if (reduction.itis17_a43_paper) {
            result.phase_one_solves = reduction.itis17_a43_paper->candidate_solves;
            result.phase_one_pivots = reduction.itis17_a43_paper->phase_one_pivots;
        }
        for (const auto &attempt : reduction.attempts) {
            if (attempt.outcome == geometry::MembershipOutcome::feasible)
                ++result.feasible_attempts;
            else if (attempt.outcome == geometry::MembershipOutcome::infeasible)
                ++result.infeasible_attempts;
            else
                ++result.uncertain_attempts;
        }
        apply_epsilon_finish(result, dataset, cloud, reduction.retained, *lp, context, options,
                             counters);
    } catch (const std::exception &failure) {
        result.status = "exception";
        result.diagnostic = failure.what();
        result.quality = evaluate_quality(dataset, {});
        result.native_status = result.status;
        result.native_retained = result.retained;
        result.native_certificates_valid = result.certificates_valid;
        result.native_ms = result.milliseconds;
    }
    return result;
}

RunResult run_btulshor(const Dataset &dataset, const AlgorithmSpec &spec,
                       const registry::Registration<LPPort> &base_highs, const Options &options,
                       std::size_t repetition) {
    auto result = base_result(dataset, spec, repetition);
    try {
        geometry::legacy_btulshor::Limits limits;
        limits.max_pivots = 100000;
        limits.max_dense_entries = 1048576;
        limits.capture_trace = false;
        limits.deadline = Clock::now() + std::chrono::milliseconds(options.timeout_ms);
        const auto started = Clock::now();
        auto outcome = geometry::legacy_btulshor::kpabep(
            dataset.points, geometry::legacy_btulshor::source_modif_port(), limits);
        result.milliseconds =
            std::chrono::duration<double, std::milli>(Clock::now() - started).count();
        result.timed_out = Clock::now() >= *limits.deadline;
        if (const auto *stopped = std::get_if<geometry::legacy_btulshor::Stopped>(&outcome)) {
            result.status = "stopped";
            result.diagnostic = stopped->message;
            result.quality = evaluate_quality(dataset, {});
            result.native_status = result.status;
            result.native_retained = result.retained;
            result.native_certificates_valid = result.certificates_valid;
            result.native_ms = result.milliseconds;
            return result;
        }
        const auto &raw = std::get<geometry::legacy_btulshor::KpabepResult>(outcome);
        result.status = "completed";
        result.retained = raw.retained_indices.size();
        result.removed = dataset.points.size() - raw.retained_indices.size();
        result.quality = evaluate_quality(dataset, raw.retained_indices);
        result.btulshor_modif_calls = raw.modif_calls;
        result.btulshor_pivots = raw.pivots;
        result.native_status = result.status;
        result.native_retained = result.retained;
        result.native_certificates_valid = result.certificates_valid;
        result.native_ms = result.milliseconds;
        if (options.epsilon_finish && !result.timed_out && result.quality.hull_preserved &&
            !result.quality.minimal) {
            auto counters = std::make_shared<SolverCounters>();
            auto highs = instrument_highs(base_highs, counters);
            const geometry::PointCloud cloud{{dataset.id}, dataset.points};
            auto lp = highs.factory(seed_program());
            ExecutionContext context;
            context.resources = std::make_shared<const ResourcePolicy>(ResourcePolicy{1, 1, 1, {}});
            context.deadline = *limits.deadline;
            context.run_id = dataset.id + "/btulshor/epsilon-finish/" + std::to_string(repetition);
            apply_epsilon_finish(result, dataset, cloud, raw.retained_indices, *lp, context,
                                 options, counters);
        }
    } catch (const std::exception &failure) {
        result.status = "exception";
        result.diagnostic = failure.what();
        result.quality = evaluate_quality(dataset, {});
        result.native_status = result.status;
        result.native_retained = result.retained;
        result.native_certificates_valid = result.certificates_valid;
        result.native_ms = result.milliseconds;
    }
    return result;
}

RunResult run_legacy_shorikov(const Dataset &dataset, const AlgorithmSpec &spec,
                              const registry::Registration<LPPort> &base_highs,
                              const Options &options, std::size_t repetition) {
    auto result = base_result(dataset, spec, repetition);
    geometry::legacy_shorikov::Method method;
    switch (spec.kind) {
    case AlgorithmKind::legacy_shorikov:
        method = geometry::legacy_shorikov::Method::sequential;
        break;
    case AlgorithmKind::legacy_goranov:
        method = geometry::legacy_shorikov::Method::goranov;
        break;
    case AlgorithmKind::legacy_bulaev:
        method = geometry::legacy_shorikov::Method::bulaev;
        break;
    case AlgorithmKind::legacy_kalev:
        method = geometry::legacy_shorikov::Method::kalev;
        break;
    default:
        throw std::logic_error("unhandled legacy Shorikov method");
    }
    try {
        geometry::legacy_shorikov::Limits limits;
        limits.max_pivots = 100000;
        limits.max_simplex_calls = 1000000;
        limits.max_dense_entries = 1048576;
        limits.deadline = Clock::now() + std::chrono::milliseconds(options.timeout_ms);
        const auto started = Clock::now();
        auto outcome = geometry::legacy_shorikov::reduce(dataset.points, method, limits);
        result.milliseconds =
            std::chrono::duration<double, std::milli>(Clock::now() - started).count();
        result.timed_out = Clock::now() >= *limits.deadline;
        if (const auto *stopped = std::get_if<geometry::legacy_shorikov::Stopped>(&outcome)) {
            result.status = "stopped";
            result.diagnostic = stopped->message;
            result.legacy_simplex_calls = stopped->simplex_calls;
            result.legacy_pivots = stopped->pivots;
            result.quality = evaluate_quality(dataset, {});
            result.native_status = result.status;
            result.native_retained = result.retained;
            result.native_ms = result.milliseconds;
            return result;
        }
        const auto &raw = std::get<geometry::legacy_shorikov::Result>(outcome);
        result.status = "completed";
        result.retained = raw.retained_indices.size();
        result.removed = dataset.points.size() - raw.retained_indices.size();
        result.quality = evaluate_quality(dataset, raw.retained_indices);
        result.legacy_simplex_calls = raw.simplex_calls;
        result.legacy_pivots = raw.pivots;
        result.legacy_batch_removals = raw.batch_removals;
        result.feasible_attempts = raw.redundant_checks;
        result.infeasible_attempts = raw.vertex_checks;
        result.native_status = result.status;
        result.native_retained = result.retained;
        result.native_ms = result.milliseconds;
        if (options.epsilon_finish && !result.timed_out && result.quality.hull_preserved &&
            !result.quality.minimal) {
            auto counters = std::make_shared<SolverCounters>();
            auto highs = instrument_highs(base_highs, counters);
            const geometry::PointCloud cloud{{dataset.id}, dataset.points};
            auto lp = highs.factory(seed_program());
            ExecutionContext context;
            context.resources = std::make_shared<const ResourcePolicy>(ResourcePolicy{1, 1, 1, {}});
            context.deadline = *limits.deadline;
            context.run_id = dataset.id + "/" + spec.short_name + "/epsilon-finish/" +
                             std::to_string(repetition);
            apply_epsilon_finish(result, dataset, cloud, raw.retained_indices, *lp, context,
                                 options, counters);
        }
    } catch (const std::exception &failure) {
        result.status = "exception";
        result.diagnostic = failure.what();
        result.quality = evaluate_quality(dataset, {});
        result.native_status = result.status;
        result.native_retained = result.retained;
        result.native_ms = result.milliseconds;
    }
    return result;
}

RunResult run_algorithm(const Dataset &dataset, const AlgorithmSpec &spec,
                        const registry::Registration<LPPort> &highs, const Options &options,
                        std::size_t repetition) {
    switch (spec.kind) {
    case AlgorithmKind::btulshor:
        return run_btulshor(dataset, spec, highs, options, repetition);
    case AlgorithmKind::legacy_shorikov:
    case AlgorithmKind::legacy_goranov:
    case AlgorithmKind::legacy_bulaev:
    case AlgorithmKind::legacy_kalev:
        return run_legacy_shorikov(dataset, spec, highs, options, repetition);
    default:
        return run_hull_algorithm(dataset, spec, highs, options, repetition);
    }
}

std::string csv_escape(const std::string &value) {
    if (value.find_first_of(",\"\r\n") == std::string::npos)
        return value;
    std::string escaped = "\"";
    for (const char ch : value) {
        if (ch == '"')
            escaped += '"';
        escaped += ch;
    }
    escaped += '"';
    return escaped;
}

void write_csv_row(std::ostream &out, const std::vector<std::string> &fields) {
    for (std::size_t index = 0; index < fields.size(); ++index) {
        if (index != 0)
            out << ',';
        out << csv_escape(fields[index]);
    }
    out << '\n';
}

std::string number(double value) {
    std::ostringstream out;
    out << std::setprecision(std::numeric_limits<double>::max_digits10) << value;
    return out.str();
}

void write_datasets(const std::filesystem::path &directory, const std::vector<Dataset> &datasets) {
    std::filesystem::create_directories(directory / "datasets");
    std::ofstream metadata(directory / "datasets.csv");
    if (!metadata)
        throw std::runtime_error("could not create datasets.csv");
    write_csv_row(metadata, {"dataset", "family", "order", "dimension", "seed", "points",
                             "true_vertices", "file"});
    for (const auto &dataset : datasets) {
        const auto filename = dataset.id + ".csv";
        std::ofstream out(directory / "datasets" / filename);
        if (!out)
            throw std::runtime_error("could not create dataset file: " + filename);
        std::vector<std::string> header{"point_index", "extreme_coordinate"};
        for (std::size_t axis = 0; axis < dataset.dimension; ++axis)
            header.push_back("x" + std::to_string(axis));
        write_csv_row(out, header);
        for (std::size_t index = 0; index < dataset.points.size(); ++index) {
            std::vector<std::string> row{
                std::to_string(index),
                dataset.expected_extreme_coordinates.contains(point_key(dataset.points[index]))
                    ? "1"
                    : "0"};
            for (const double coordinate : dataset.points[index])
                row.push_back(number(coordinate));
            write_csv_row(out, row);
        }
        write_csv_row(metadata,
                      {dataset.id, dataset.family, dataset.order, std::to_string(dataset.dimension),
                       std::to_string(dataset.seed), std::to_string(dataset.points.size()),
                       std::to_string(dataset.expected_extreme_coordinates.size()), filename});
    }
}

void write_raw_results(const std::filesystem::path &directory,
                       const std::vector<RunResult> &results) {
    std::ofstream out(directory / "raw_results.csv");
    if (!out)
        throw std::runtime_error("could not create raw_results.csv");
    write_csv_row(out, {"dataset",
                        "family",
                        "order",
                        "dimension",
                        "seed",
                        "points",
                        "true_vertices",
                        "algorithm",
                        "provider_id",
                        "repetition",
                        "milliseconds",
                        "timed_out",
                        "status",
                        "diagnostic",
                        "retained",
                        "removed",
                        "missing_extremes",
                        "extra_retained",
                        "duplicate_retained",
                        "hull_preserved",
                        "minimal",
                        "certificates_valid",
                        "reported_lp_calls",
                        "child_lp_calls",
                        "highs_calls",
                        "highs_rows",
                        "highs_columns",
                        "highs_iteration_reports",
                        "highs_simplex_iterations",
                        "phase_one_solves",
                        "phase_one_pivots",
                        "btulshor_modif_calls",
                        "btulshor_pivots",
                        "legacy_simplex_calls",
                        "legacy_pivots",
                        "legacy_batch_removals",
                        "feasible_attempts",
                        "infeasible_attempts",
                        "uncertain_attempts",
                        "native_status",
                        "native_retained",
                        "native_certificates_valid",
                        "epsilon_finish_used",
                        "epsilon_removals",
                        "epsilon_uncertain",
                        "epsilon_lp_calls",
                        "epsilon_fallback_calls",
                        "native_ms",
                        "finish_ms"});
    for (const auto &result : results) {
        write_csv_row(out, {result.dataset,
                            result.family,
                            result.order,
                            std::to_string(result.dimension),
                            std::to_string(result.seed),
                            std::to_string(result.points),
                            std::to_string(result.true_vertices),
                            result.algorithm,
                            result.provider_id,
                            std::to_string(result.repetition),
                            number(result.milliseconds),
                            result.timed_out ? "1" : "0",
                            result.status,
                            result.diagnostic,
                            std::to_string(result.retained),
                            std::to_string(result.removed),
                            std::to_string(result.quality.missing_extremes),
                            std::to_string(result.quality.extra_retained),
                            std::to_string(result.quality.duplicate_retained),
                            result.quality.hull_preserved ? "1" : "0",
                            result.quality.minimal ? "1" : "0",
                            approximate_algorithm(result.algorithm)
                                ? "na"
                                : (result.certificates_valid ? "1" : "0"),
                            std::to_string(result.reported_lp_calls),
                            std::to_string(result.child_lp_calls),
                            std::to_string(result.highs_calls),
                            std::to_string(result.highs_rows),
                            std::to_string(result.highs_columns),
                            std::to_string(result.highs_iteration_reports),
                            std::to_string(result.highs_simplex_iterations),
                            std::to_string(result.phase_one_solves),
                            std::to_string(result.phase_one_pivots),
                            std::to_string(result.btulshor_modif_calls),
                            std::to_string(result.btulshor_pivots),
                            std::to_string(result.legacy_simplex_calls),
                            std::to_string(result.legacy_pivots),
                            std::to_string(result.legacy_batch_removals),
                            std::to_string(result.feasible_attempts),
                            std::to_string(result.infeasible_attempts),
                            std::to_string(result.uncertain_attempts),
                            result.native_status,
                            std::to_string(result.native_retained),
                            approximate_algorithm(result.algorithm)
                                ? "na"
                                : (result.native_certificates_valid ? "1" : "0"),
                            result.epsilon_finish_used ? "1" : "0",
                            std::to_string(result.epsilon_removals),
                            std::to_string(result.epsilon_uncertain),
                            std::to_string(result.epsilon_lp_calls),
                            std::to_string(result.epsilon_fallback_calls),
                            number(result.native_ms),
                            number(result.finish_ms)});
    }
}

double median(std::vector<double> values) {
    if (values.empty())
        return std::numeric_limits<double>::quiet_NaN();
    std::sort(values.begin(), values.end());
    const auto middle = values.size() / 2;
    if (values.size() % 2 != 0)
        return values[middle];
    return (values[middle - 1] + values[middle]) / 2.0;
}

struct SummaryRow {
    const Dataset *dataset{};
    std::string algorithm;
    std::string provider_id;
    double median_ms{};
    double median_native_ms{};
    double median_finish_ms{};
    double minimum_ms{};
    double maximum_ms{};
    std::size_t speed_rank{};
    std::size_t valid_speed_rank{};
    bool quality_consistent{};
    bool work_consistent{};
    RunResult representative{};
};

std::vector<std::string> selected_algorithms_from_results(const std::vector<RunResult> &results);

std::vector<SummaryRow> summarize(const std::vector<Dataset> &datasets,
                                  const std::vector<RunResult> &results) {
    std::vector<SummaryRow> rows;
    for (const auto &dataset : datasets) {
        for (const auto &spec : selected_algorithms_from_results(results)) {
            std::vector<const RunResult *> group;
            for (const auto &result : results)
                if (result.dataset == dataset.id && result.algorithm == spec)
                    group.push_back(&result);
            if (group.empty())
                continue;
            SummaryRow summary;
            summary.dataset = &dataset;
            summary.algorithm = spec;
            summary.provider_id = group.front()->provider_id;
            std::vector<double> times;
            std::vector<double> native_times;
            std::vector<double> finish_times;
            for (const auto *result : group) {
                times.push_back(result->milliseconds);
                native_times.push_back(result->native_ms);
                finish_times.push_back(result->finish_ms);
            }
            summary.median_ms = median(times);
            summary.median_native_ms = median(native_times);
            summary.median_finish_ms = median(finish_times);
            summary.minimum_ms = *std::min_element(times.begin(), times.end());
            summary.maximum_ms = *std::max_element(times.begin(), times.end());
            summary.representative = *group.front();
            summary.quality_consistent =
                std::all_of(group.begin(), group.end(), [&](const auto *r) {
                    return r->quality.missing_extremes == group.front()->quality.missing_extremes &&
                           r->quality.extra_retained == group.front()->quality.extra_retained &&
                           r->quality.duplicate_retained ==
                               group.front()->quality.duplicate_retained &&
                           r->retained == group.front()->retained;
                });
            summary.work_consistent = std::all_of(group.begin(), group.end(), [&](const auto *r) {
                return r->reported_lp_calls == group.front()->reported_lp_calls &&
                       r->highs_calls == group.front()->highs_calls &&
                       r->highs_simplex_iterations == group.front()->highs_simplex_iterations &&
                       r->phase_one_pivots == group.front()->phase_one_pivots &&
                       r->btulshor_modif_calls == group.front()->btulshor_modif_calls &&
                       r->btulshor_pivots == group.front()->btulshor_pivots &&
                       r->legacy_simplex_calls == group.front()->legacy_simplex_calls &&
                       r->legacy_pivots == group.front()->legacy_pivots &&
                       r->legacy_batch_removals == group.front()->legacy_batch_removals &&
                       r->epsilon_lp_calls == group.front()->epsilon_lp_calls &&
                       r->epsilon_fallback_calls == group.front()->epsilon_fallback_calls &&
                       r->epsilon_removals == group.front()->epsilon_removals &&
                       r->epsilon_uncertain == group.front()->epsilon_uncertain;
            });
            rows.push_back(std::move(summary));
        }
        auto dataset_rows = std::vector<SummaryRow *>{};
        for (auto &row : rows)
            if (row.dataset == &dataset)
                dataset_rows.push_back(&row);
        std::sort(
            dataset_rows.begin(), dataset_rows.end(),
            [](const auto *left, const auto *right) { return left->median_ms < right->median_ms; });
        for (std::size_t index = 0; index < dataset_rows.size(); ++index)
            dataset_rows[index]->speed_rank = index + 1;
        auto valid_rows = dataset_rows;
        valid_rows.erase(std::remove_if(valid_rows.begin(), valid_rows.end(),
                                        [](const auto *row) {
                                            const auto &r = row->representative;
                                            return !r.quality.hull_preserved ||
                                                   r.epsilon_removals != 0 ||
                                                   (r.status != "complete" &&
                                                    r.status != "completed" &&
                                                    r.status != "complete-epsilon") ||
                                                   (!approximate_algorithm(r.algorithm) &&
                                                    !r.certificates_valid);
                                        }),
                         valid_rows.end());
        for (std::size_t index = 0; index < valid_rows.size(); ++index)
            valid_rows[index]->valid_speed_rank = index + 1;
    }
    return rows;
}

std::vector<std::string> selected_algorithms_from_results(const std::vector<RunResult> &results) {
    std::vector<std::string> names;
    for (const auto &spec : algorithm_specs()) {
        if (std::any_of(results.begin(), results.end(), [&](const RunResult &result) {
                return result.algorithm == spec.short_name;
            }))
            names.push_back(spec.short_name);
    }
    return names;
}

void write_summary_csv(const std::filesystem::path &directory,
                       const std::vector<SummaryRow> &rows) {
    std::ofstream out(directory / "summary.csv");
    if (!out)
        throw std::runtime_error("could not create summary.csv");
    write_csv_row(out, {"dataset",
                        "family",
                        "order",
                        "dimension",
                        "points",
                        "true_vertices",
                        "algorithm",
                        "median_ms",
                        "min_ms",
                        "max_ms",
                        "speed_rank",
                        "valid_speed_rank",
                        "status",
                        "retained",
                        "missing_extremes",
                        "extra_retained",
                        "duplicate_retained",
                        "hull_preserved",
                        "minimal",
                        "certificates_valid",
                        "reported_lp_calls",
                        "highs_calls",
                        "highs_simplex_iterations",
                        "phase_one_solves",
                        "phase_one_pivots",
                        "btulshor_modif_calls",
                        "btulshor_pivots",
                        "legacy_simplex_calls",
                        "legacy_pivots",
                        "legacy_batch_removals",
                        "feasible_attempts",
                        "infeasible_attempts",
                        "uncertain_attempts",
                        "highs_iteration_reports",
                        "quality_consistent",
                        "work_consistent",
                        "native_status",
                        "native_retained",
                        "native_certificates_valid",
                        "epsilon_finish_used",
                        "epsilon_removals",
                        "epsilon_uncertain",
                        "epsilon_lp_calls",
                        "epsilon_fallback_calls",
                        "native_ms",
                        "finish_ms"});
    for (const auto &row : rows) {
        const auto &r = row.representative;
        write_csv_row(
            out, {row.dataset->id,
                  row.dataset->family,
                  row.dataset->order,
                  std::to_string(row.dataset->dimension),
                  std::to_string(row.dataset->points.size()),
                  std::to_string(row.dataset->expected_extreme_coordinates.size()),
                  row.algorithm,
                  number(row.median_ms),
                  number(row.minimum_ms),
                  number(row.maximum_ms),
                  std::to_string(row.speed_rank),
                  std::to_string(row.valid_speed_rank),
                  r.status,
                  std::to_string(r.retained),
                  std::to_string(r.quality.missing_extremes),
                  std::to_string(r.quality.extra_retained),
                  std::to_string(r.quality.duplicate_retained),
                  r.quality.hull_preserved ? "1" : "0",
                  r.quality.minimal ? "1" : "0",
                  approximate_algorithm(row.algorithm) ? "na" : (r.certificates_valid ? "1" : "0"),
                  std::to_string(r.reported_lp_calls),
                  std::to_string(r.highs_calls),
                  std::to_string(r.highs_simplex_iterations),
                  std::to_string(r.phase_one_solves),
                  std::to_string(r.phase_one_pivots),
                  std::to_string(r.btulshor_modif_calls),
                  std::to_string(r.btulshor_pivots),
                  std::to_string(r.legacy_simplex_calls),
                  std::to_string(r.legacy_pivots),
                  std::to_string(r.legacy_batch_removals),
                  std::to_string(r.feasible_attempts),
                  std::to_string(r.infeasible_attempts),
                  std::to_string(r.uncertain_attempts),
                  std::to_string(r.highs_iteration_reports),
                  row.quality_consistent ? "1" : "0",
                  row.work_consistent ? "1" : "0",
                  r.native_status,
                  std::to_string(r.native_retained),
                  approximate_algorithm(row.algorithm) ? "na"
                                                       : (r.native_certificates_valid ? "1" : "0"),
                  r.epsilon_finish_used ? "1" : "0",
                  std::to_string(r.epsilon_removals),
                  std::to_string(r.epsilon_uncertain),
                  std::to_string(r.epsilon_lp_calls),
                  std::to_string(r.epsilon_fallback_calls),
                  number(row.median_native_ms),
                  number(row.median_finish_ms)});
    }
}

void write_markdown(const std::filesystem::path &directory, const Options &options,
                    const std::vector<SummaryRow> &rows) {
    std::ofstream out(directory / "report.md");
    if (!out)
        throw std::runtime_error("could not create report.md");
    out << "# Hull reducer benchmark\n\n"
        << "Deterministic finite-binary64 point-cloud benchmark. Timing excludes dataset generation, "
           "registration, and workspace creation; it includes reduction, LP/phase-I work, and exact "
           "certificate checks performed by the reducer, and optional epsilon cleanup.\n\n"
        << "- Dimensions:";
    for (const auto dimension : options.dimensions)
        out << ' ' << dimension;
    out << "\n- Target points: " << options.points << "\n- Repetitions: " << options.repeats
        << "\n- Warmups: " << options.warmup << "\n- Per-run timeout: " << options.timeout_ms
        << " ms"
        << "\n- Epsilon finish: " << (options.epsilon_finish ? "enabled" : "disabled")
        << (options.epsilon_finish ? " (epsilon " + number(options.epsilon) + ")" : "")
        << "\n- Master seed: " << options.seed << "\n\n"
        << "Quality is measured against constructed ground truth: `missing` counts true extreme "
           "coordinates absent from the output, `extra` counts retained non-extreme coordinates, and "
           "`dups` counts repeated retained coordinates. `minimal` requires the exact unique extreme "
           "coordinate set. BTULSHOR and the legacy Shorikov-school entries have no exact deletion certificates; their quality is therefore "
           "reported independently. `certificates_valid` covers native reducer deletions only; "
           "`epsilon_removals` counts additional tolerance-only deletions. The two A44 provider "
           "IDs share one implementation.\n\n";

    std::vector<std::string> aggregate_algorithms;
    std::vector<std::string> aggregate_families;
    for (const auto &row : rows) {
        if (std::find(aggregate_algorithms.begin(), aggregate_algorithms.end(), row.algorithm) ==
            aggregate_algorithms.end())
            aggregate_algorithms.push_back(row.algorithm);
        if (std::find(aggregate_families.begin(), aggregate_families.end(), row.dataset->family) ==
            aggregate_families.end())
            aggregate_families.push_back(row.dataset->family);
    }

    out << "## Aggregate\n\n"
        << "`finished` counts complete reducer phases and completed approximate runs; it does not imply "
           "minimality. Times are medians of per-dataset median runtimes. Work columns are totals.\n\n"
        << "| algorithm | datasets | finished | minimal | lost vertices | median ms | native ms | "
           "finish ms | mean retained | mean extra | epsilon removed | epsilon fallback | HiGHS pivots | "
           "phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch |\n"
        << "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|\n";
    std::size_t invalid_certificates = 0;
    for (const auto &algorithm : aggregate_algorithms) {
        std::vector<const SummaryRow *> group;
        for (const auto &row : rows)
            if (row.algorithm == algorithm)
                group.push_back(&row);
        std::vector<double> times;
        std::vector<double> native_times;
        std::vector<double> finish_times;
        std::size_t finished = 0;
        std::size_t minimal = 0;
        std::size_t lost_vertices = 0;
        double retained = 0.0;
        double extra = 0.0;
        std::uint64_t highs_pivots = 0;
        std::uint64_t phase_one_pivots = 0;
        std::uint64_t btulshor_pivots = 0;
        std::uint64_t legacy_simplex_calls = 0;
        std::uint64_t legacy_pivots = 0;
        std::size_t legacy_batch_removals = 0;
        std::size_t epsilon_removals = 0;
        std::uint64_t epsilon_fallback_calls = 0;
        for (const auto *row : group) {
            const auto &r = row->representative;
            times.push_back(row->median_ms);
            native_times.push_back(row->median_native_ms);
            finish_times.push_back(row->median_finish_ms);
            finished +=
                r.status == "complete" || r.status == "completed" || r.status == "complete-epsilon";
            minimal += r.quality.minimal;
            lost_vertices += r.quality.missing_extremes;
            retained += static_cast<double>(r.retained);
            extra += static_cast<double>(r.quality.extra_retained);
            highs_pivots += r.highs_simplex_iterations;
            phase_one_pivots += r.phase_one_pivots;
            btulshor_pivots += r.btulshor_pivots;
            legacy_simplex_calls += r.legacy_simplex_calls;
            legacy_pivots += r.legacy_pivots;
            legacy_batch_removals += r.legacy_batch_removals;
            epsilon_removals += r.epsilon_removals;
            epsilon_fallback_calls += r.epsilon_fallback_calls;
            invalid_certificates += !approximate_algorithm(algorithm) && !r.certificates_valid;
        }
        out << "| " << algorithm << " | " << group.size() << " | " << finished << " | " << minimal
            << " | " << lost_vertices << " | " << number(median(times)) << " | "
            << number(median(native_times)) << " | " << number(median(finish_times)) << " | "
            << number(retained / static_cast<double>(group.size())) << " | "
            << number(extra / static_cast<double>(group.size())) << " | " << epsilon_removals
            << " | " << epsilon_fallback_calls << " | " << highs_pivots << " | " << phase_one_pivots
            << " | " << btulshor_pivots << " | " << legacy_simplex_calls << " | " << legacy_pivots
            << " | " << legacy_batch_removals << " |\n";
    }
    out << "\nInvalid exact-certificate results: " << invalid_certificates << ".\n\n"
        << "### Minimal outputs by family\n\n| algorithm |";
    for (const auto &family : aggregate_families)
        out << ' ' << family << " |";
    out << "\n|---|";
    for (std::size_t index = 0; index < aggregate_families.size(); ++index)
        out << "---:|";
    out << '\n';
    for (const auto &algorithm : aggregate_algorithms) {
        out << "| " << algorithm << " |";
        for (const auto &family : aggregate_families) {
            std::size_t total = 0;
            std::size_t minimal = 0;
            for (const auto &row : rows)
                if (row.algorithm == algorithm && row.dataset->family == family) {
                    ++total;
                    minimal += row.representative.quality.minimal;
                }
            out << ' ' << minimal << '/' << total << " |";
        }
        out << '\n';
    }
    out << '\n';

    std::string current_dataset;
    for (const auto &row : rows) {
        if (row.dataset->id != current_dataset) {
            current_dataset = row.dataset->id;
            out << "## " << current_dataset << "\n\n"
                << "Points " << row.dataset->points.size() << ", true vertices "
                << row.dataset->expected_extreme_coordinates.size() << "\n\n"
                << "| algorithm | median ms | native ms | finish ms | retained/true | missing | extra | "
                   "dups | native uncertain | eps uncertain | eps removed | eps fallback | LP calls | "
                   "HiGHS pivots | phase-I pivots | BTULSHOR pivots | legacy calls | legacy pivots | legacy batch | status |\n"
                << "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|\n";
        }
        const auto &r = row.representative;
        out << "| " << row.algorithm << " | " << number(row.median_ms) << " | "
            << number(row.median_native_ms) << " | " << number(row.median_finish_ms) << " | "
            << r.retained << "/" << row.dataset->expected_extreme_coordinates.size() << " | "
            << r.quality.missing_extremes << " | " << r.quality.extra_retained << " | "
            << r.quality.duplicate_retained << " | " << r.uncertain_attempts << " | "
            << r.epsilon_uncertain << " | " << r.epsilon_removals << " | "
            << r.epsilon_fallback_calls << " | " << r.reported_lp_calls << " | "
            << r.highs_simplex_iterations << " | " << r.phase_one_pivots << " | "
            << r.btulshor_pivots << " | " << r.legacy_simplex_calls << " | " << r.legacy_pivots
            << " | " << r.legacy_batch_removals << " | " << r.status << " |\n";
    }
    out << "\n## Files\n\n- `datasets.csv` and `datasets/*.csv`: generated point sets and ground-truth labels.\n"
           "- `raw_results.csv`: every measured repetition.\n"
           "- `summary.csv`: median timing and quality/work aggregates.\n";
}

} // namespace

int main(int argc, char **argv) {
    try {
        const auto options = parse_options(argc, argv);
        const auto algorithms = selected_algorithms(options);
        const auto datasets = make_datasets(options);
        const auto highs = accepted_highs();
        const std::filesystem::path output(options.output_dir);
        std::filesystem::create_directories(output);
        write_datasets(output, datasets);

        std::vector<RunResult> results;
        results.reserve(datasets.size() * algorithms.size() * (options.repeats + options.warmup));
        for (const auto &dataset : datasets) {
            std::cout << "dataset " << dataset.id << " points=" << dataset.points.size()
                      << " true_vertices=" << dataset.expected_extreme_coordinates.size()
                      << std::endl;
            for (std::size_t warmup = 0; warmup < options.warmup; ++warmup) {
                for (const auto &algorithm : algorithms)
                    static_cast<void>(run_algorithm(dataset, algorithm, highs, options, warmup));
            }
            for (std::size_t repetition = 0; repetition < options.repeats; ++repetition) {
                auto order = algorithms;
                std::rotate(order.begin(),
                            order.begin() +
                                static_cast<std::ptrdiff_t>((repetition + text_hash(dataset.id)) %
                                                            order.size()),
                            order.end());
                for (const auto &algorithm : order) {
                    auto result = run_algorithm(dataset, algorithm, highs, options, repetition);
                    std::cout << "  " << std::left << std::setw(13) << algorithm.short_name
                              << std::right << std::fixed << std::setprecision(3) << std::setw(10)
                              << result.milliseconds << " ms  retained=" << result.retained
                              << " missing=" << result.quality.missing_extremes
                              << " status=" << result.status << std::endl;
                    results.push_back(std::move(result));
                }
            }
        }
        write_raw_results(output, results);
        const auto summary = summarize(datasets, results);
        write_summary_csv(output, summary);
        write_markdown(output, options, summary);
        std::cout << "wrote " << (output / "report.md").string() << std::endl;
        return 0;
    } catch (const std::exception &failure) {
        std::cerr << "hull_reducer_benchmark: " << failure.what() << '\n';
        return 1;
    }
}
