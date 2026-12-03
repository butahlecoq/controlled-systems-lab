#include <csl/geometry/legacy_kalev_hull.hpp>

#include <cstdint>
#include <cstring>
#include <memory>
#include <unordered_map>
#include <string>
#include <string_view>
#include <utility>
#include <variant>
#include <vector>

namespace csl::geometry {
namespace {

struct VectorHash {
    std::size_t operator()(const Vector &point) const noexcept {
        std::size_t hash = 1469598103934665603ULL;
        for (double value : point) {
            if (value == 0.0)
                value = 0.0;
            std::uint64_t bits{};
            std::memcpy(&bits, &value, sizeof(bits));
            hash ^=
                static_cast<std::size_t>(bits) + 0x9e3779b97f4a7c15ULL + (hash << 6) + (hash >> 2);
        }
        return hash;
    }
};

struct LegacyMethod {
    std::string_view id;
    std::string_view version;
};

LegacyMethod method_identity(legacy_shorikov::Method method) {
    switch (method) {
    case legacy_shorikov::Method::sequential:
        return {"csl.hull.legacy-sequential", "1.0.0"};
    case legacy_shorikov::Method::goranov:
        return {"csl.hull.legacy-goranov", "1.0.0"};
    case legacy_shorikov::Method::bulaev:
        return {"csl.hull.legacy-bulaev", "1.0.0"};
    case legacy_shorikov::Method::kalev:
        return {"csl.hull.legacy-kalev", "1.0.0"};
    }
    return {"csl.hull.legacy-unknown", "1.0.0"};
}

class LegacyHullWorkspace final : public HullReducerWorkspace {
  public:
    explicit LegacyHullWorkspace(legacy_shorikov::Method method) : method_(method) {}

    HullReductionResult reduce(const PointCloud &cloud, LPWorkspace &,
                               const ExecutionContext &) override {
        // Projection-plane and recursive reachability clouds routinely repeat the
        // same boundary point. Exact duplicates are never extreme points, but the
        // legacy simplex can cycle on their degenerate basis columns. Canonicalize
        // exact duplicates before the source-faithful reducer and map the retained
        // unique indices back to the caller's original point identities.
        std::vector<Vector> points;
        std::vector<std::size_t> original_ids;
        std::unordered_map<Vector, std::size_t, VectorHash> first_seen;
        points.reserve(cloud.points.size());
        original_ids.reserve(cloud.points.size());
        for (std::size_t index = 0; index < cloud.points.size(); ++index) {
            const auto &point = cloud.points[index];
            if (first_seen.emplace(point, points.size()).second) {
                points.push_back(point);
                original_ids.push_back(index);
            }
        }

        const auto outcome = legacy_shorikov::reduce(points, method_);
        if (const auto *result = std::get_if<legacy_shorikov::Result>(&outcome)) {
            std::vector<std::size_t> retained;
            retained.reserve(result->retained_indices.size());
            for (const auto index : result->retained_indices)
                retained.push_back(original_ids[index]);
            HullReduction output{ReductionStatus::complete, std::move(retained),
                                 std::vector<RemovalCertificate>{}, 0,
                                 std::vector<MembershipAttempt>{}};
            return output;
        }
        return HullReduction{ReductionStatus::incomplete, {}, {}, 0, {}};
    }

  private:
    legacy_shorikov::Method method_;
};

} // namespace

registry::Registration<registry::HullReducerPort>
make_legacy_hull_reducer_registration(legacy_shorikov::Method method) {
    const auto identity = method_identity(method);
    return {{{std::string{identity.id}}, std::string{identity.version}},
            [](const PointCloud &, const registry::Requirements &) -> registry::Capability {
                return registry::Offer{};
            },
            [method](const PointCloud &) { return std::make_unique<LegacyHullWorkspace>(method); }};
}

registry::Registration<registry::HullReducerPort> make_legacy_kalev_hull_reducer_registration() {
    return make_legacy_hull_reducer_registration(legacy_shorikov::Method::kalev);
}

} // namespace csl::geometry
