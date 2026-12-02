#pragma once

#include <csl/geometry/hull_reducer.hpp>
#include <csl/geometry/legacy_shorikov.hpp>

namespace csl::geometry {

// Experimental adapters for the approximate legacy reducers. They return the
// legacy retained subset without exact deletion certificates, so consumers must
// explicitly admit uncertified reductions and compare the resulting set.
registry::Registration<registry::HullReducerPort>
make_legacy_hull_reducer_registration(legacy_shorikov::Method method);

registry::Registration<registry::HullReducerPort>
make_legacy_kalev_hull_reducer_registration();

} // namespace csl::geometry
