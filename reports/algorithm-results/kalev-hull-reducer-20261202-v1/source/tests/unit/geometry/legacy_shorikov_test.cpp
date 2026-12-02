#include <doctest/doctest.h>

#include <csl/geometry/legacy_shorikov.hpp>

#include <chrono>
#include <set>
#include <stop_token>
#include <vector>

using namespace csl::geometry::legacy_shorikov;

namespace {

const std::vector<csl::Vector> square_with_center{{0, 0}, {1, 0},     {1, 1},
                                                  {0, 1}, {0.5, 0.5}, {1, 0}};
const std::set<csl::Vector> square_vertices{{0, 0}, {1, 0}, {1, 1}, {0, 1}};

std::set<csl::Vector> retained_coordinates(const std::vector<csl::Vector> &points,
                                           const std::vector<std::size_t> &indices) {
    std::set<csl::Vector> coordinates;
    for (const auto index : indices) {
        REQUIRE(index < points.size());
        coordinates.insert(points[index]);
    }
    return coordinates;
}

} // namespace

TEST_CASE("sequential and Goranov legacy reducers recover the unique square vertices") {
    for (const auto method : {Method::sequential, Method::goranov}) {
        const auto outcome = reduce(square_with_center, method);
        REQUIRE(std::holds_alternative<Result>(outcome));
        const auto &result = std::get<Result>(outcome);
        CHECK(result.retained_indices.size() == square_vertices.size());
        CHECK(retained_coordinates(square_with_center, result.retained_indices) == square_vertices);
        CHECK(result.simplex_calls > 0);
        CHECK(result.redundant_checks + result.vertex_checks == result.simplex_calls);
    }
}

TEST_CASE("Bulaev legacy batch reducer keeps every vertex and records batch work") {
    const auto outcome = reduce(square_with_center, Method::bulaev);
    REQUIRE(std::holds_alternative<Result>(outcome));
    const auto &result = std::get<Result>(outcome);
    const auto coordinates = retained_coordinates(square_with_center, result.retained_indices);
    CHECK(std::includes(coordinates.begin(), coordinates.end(), square_vertices.begin(),
                        square_vertices.end()));
    CHECK(result.retained_indices.size() == coordinates.size());
    CHECK(result.batch_removals > 0);
    CHECK(result.redundant_checks + result.vertex_checks == result.simplex_calls);
}

TEST_CASE("Kalev completion removes basis columns skipped by the Bulaev batch pass") {
    // The seven-point example from the Bulaev/Shorikov paper. The batch pass
    // retains B(2,2) together with the true triangle E,F,G; Kalev completion
    // removes that leftover without changing the hull.
    const std::vector<csl::Vector> points{{1, 1}, {2, 2}, {0, 1.5}, {1, 0.5},
                                          {3, 1}, {1, 3}, {-1, 0}};
    const std::set<csl::Vector> vertices{{3, 1}, {1, 3}, {-1, 0}};
    const auto batch = reduce(points, Method::bulaev);
    REQUIRE(std::holds_alternative<Result>(batch));
    CHECK(std::get<Result>(batch).retained_indices.size() == vertices.size() + 1);

    const auto completed = reduce(points, Method::kalev);
    REQUIRE(std::holds_alternative<Result>(completed));
    const auto &result = std::get<Result>(completed);
    CHECK(result.retained_indices.size() == vertices.size());
    CHECK(retained_coordinates(points, result.retained_indices) == vertices);
    CHECK(result.batch_removals > 0);
    CHECK(result.redundant_checks + result.vertex_checks == result.simplex_calls);
}

TEST_CASE("legacy reducers honor deadline, capacity, pivot, and cancellation guards") {
    Limits limits;
    limits.deadline = std::chrono::steady_clock::now() - std::chrono::milliseconds(1);
    auto stopped = reduce(square_with_center, Method::sequential, limits);
    REQUIRE(std::holds_alternative<Stopped>(stopped));
    CHECK(std::get<Stopped>(stopped).reason == StopReason::deadline_expired);

    limits = {};
    limits.max_dense_entries = 1;
    stopped = reduce(square_with_center, Method::sequential, limits);
    REQUIRE(std::holds_alternative<Stopped>(stopped));
    CHECK(std::get<Stopped>(stopped).reason == StopReason::capacity_limit);

    const std::vector<csl::Vector> interior_first{{0.5, 0.5}, {0, 0}, {1, 0}, {1, 1}, {0, 1}};
    limits = {};
    limits.max_pivots = 0;
    stopped = reduce(interior_first, Method::sequential, limits);
    REQUIRE(std::holds_alternative<Stopped>(stopped));
    CHECK(std::get<Stopped>(stopped).reason == StopReason::pivot_limit);

    std::stop_source cancellation;
    cancellation.request_stop();
    limits = {};
    limits.cancellation = cancellation.get_token();
    stopped = reduce(square_with_center, Method::sequential, limits);
    REQUIRE(std::holds_alternative<Stopped>(stopped));
    CHECK(std::get<Stopped>(stopped).reason == StopReason::cancelled);
}

TEST_CASE("legacy reducers reject empty coordinate vectors and accept empty clouds") {
    const auto empty = reduce({}, Method::sequential);
    REQUIRE(std::holds_alternative<Result>(empty));
    CHECK(std::get<Result>(empty).retained_indices.empty());

    const std::vector<csl::Vector> invalid{{}};
    const auto stopped = reduce(invalid, Method::sequential);
    REQUIRE(std::holds_alternative<Stopped>(stopped));
    CHECK(std::get<Stopped>(stopped).reason == StopReason::invalid_input);
}
