#pragma once

#include <csl/geometry/hull_reducer.hpp>
#include <csl/geometry/legacy_kalev_hull.hpp>

#include <cstdlib>
#include <stdexcept>
#include <string>

namespace csl_reporting {

struct ReducerSelection {
    csl::registry::Registration<csl::registry::HullReducerPort> registration;
    bool uncertified{};
};

// CSL_HULL_REDUCER=lp selects the certified LP reducer; legacy-sequential,
// legacy-goranov, legacy-bulaev and legacy-kalev select approximate legacy
// reducers and require callers to admit uncertified reductions explicitly.
inline ReducerSelection select_hull_reducer() {
    const char *setting = std::getenv("CSL_HULL_REDUCER");
    const std::string name = setting ? setting : "lp";
    if (name == "legacy-sequential")
        return {csl::geometry::make_legacy_hull_reducer_registration(
                    csl::geometry::legacy_shorikov::Method::sequential),
                true};
    if (name == "legacy-goranov")
        return {csl::geometry::make_legacy_hull_reducer_registration(
                    csl::geometry::legacy_shorikov::Method::goranov),
                true};
    if (name == "legacy-bulaev")
        return {csl::geometry::make_legacy_hull_reducer_registration(
                    csl::geometry::legacy_shorikov::Method::bulaev),
                true};
    if (name == "legacy-kalev")
        return {csl::geometry::make_legacy_hull_reducer_registration(
                    csl::geometry::legacy_shorikov::Method::kalev),
                true};
    if (name != "lp")
        throw std::runtime_error("CSL_HULL_REDUCER must be lp or a legacy-* method");
    return {csl::geometry::make_lp_hull_reducer_registration(), false};
}

} // namespace csl_reporting
