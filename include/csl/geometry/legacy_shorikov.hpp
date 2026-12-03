#pragma once

#include <csl/core/values.hpp>

#include <chrono>
#include <cstddef>
#include <optional>
#include <span>
#include <stop_token>
#include <string>
#include <variant>
#include <vector>

namespace csl::geometry::legacy_shorikov {

inline constexpr std::string_view sequential_source_id = "csl.legacy.shorikov.sequential.source-v1";
inline constexpr std::string_view goranov_source_id =
    "csl.legacy.shorikov.goranov-pretender.source-v1";
inline constexpr std::string_view bulaev_source_id =
    "csl.legacy.shorikov.bulaev-basis-batch.source-v1";
inline constexpr std::string_view kalev_source_id =
    "csl.legacy.shorikov.kalev-incremental-completion.source-v1";

enum class Method { sequential, goranov, bulaev, kalev };

struct Limits {
    std::size_t max_pivots{100000};
    std::size_t max_simplex_calls{1000000};
    std::size_t max_dense_entries{1048576};
    std::stop_token cancellation;
    std::optional<std::chrono::steady_clock::time_point> deadline;
};

enum class StopReason {
    invalid_input,
    capacity_limit,
    pivot_limit,
    simplex_call_limit,
    no_forward_progress,
    singular_basis,
    no_ratio_test_row,
    non_finite_arithmetic,
    cancelled,
    deadline_expired,
};

struct Result {
    std::vector<std::size_t> retained_indices;
    std::size_t simplex_calls{};
    std::size_t pivots{};
    std::size_t redundant_checks{};
    std::size_t vertex_checks{};
    std::size_t batch_removals{};
};

struct Stopped {
    StopReason reason;
    std::string message;
    std::size_t simplex_calls{};
    std::size_t pivots{};
};

template <class T> using Outcome = std::variant<T, Stopped>;

// Source-faithful benchmark reducers for the archived Python/MATLAB phase-I
// routines. They intentionally do not produce exact HullReducerPort deletion
// certificates. Goranov and Bulaev use the standalone drivers' normalized
// L-infinity ordering. Bulaev uses the older normalized unit-row batch criterion
// and stops rather than looping when a batch makes no forward progress.
// kalev is a benchmark adaptation: it keeps Bulaev's batch-deletion logic,
// uses incremental tableau pivots in both phases, then runs the sequential
// reducer over only its survivors to remove leftovers.
Outcome<Result> reduce(std::span<const Vector> points, Method method, const Limits &limits = {});

std::string_view source_id(Method method);

} // namespace csl::geometry::legacy_shorikov
