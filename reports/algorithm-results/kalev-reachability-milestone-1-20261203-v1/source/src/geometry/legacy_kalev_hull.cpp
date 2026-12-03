#include <csl/geometry/legacy_kalev_hull.hpp>

#include <memory>
#include <string>
#include <string_view>
#include <utility>
#include <variant>
#include <vector>

namespace csl::geometry {
namespace {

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
        std::vector<Vector> points;
        points.reserve(cloud.points.size());
        for (const auto &point : cloud.points)
            points.push_back(point);

        const auto outcome = legacy_shorikov::reduce(points, method_);
        if (const auto *result = std::get_if<legacy_shorikov::Result>(&outcome)) {
            HullReduction output{ReductionStatus::complete, result->retained_indices,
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
