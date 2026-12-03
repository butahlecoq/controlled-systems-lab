#include <csl/geometry/legacy_shorikov.hpp>
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

using csl::Vector;
using csl::geometry::legacy_shorikov::Method;

int main(int argc, char** argv) {
    if (argc < 4) { std::cerr << "usage: reduce_csv CSV STAGE METHOD [MAX_PIVOTS]\n"; return 2; }
    std::ifstream in(argv[1]);
    std::string line;
    std::getline(in, line);
    std::stringstream header(line);
    std::string cell; std::vector<std::string> cols;
    while (std::getline(header, cell, ',')) cols.push_back(cell);
    // coordinate columns: those not metadata and whose header is not stage/point_id/case_id
    std::vector<std::size_t> coord;
    for (std::size_t i=0;i<cols.size();++i)
        if (cols[i]!="case_id" && cols[i]!="stage" && cols[i]!="point_id" && cols[i]!="time_s" && cols[i]!="plane" && cols[i]!="point" && cols[i]!="kind" && cols[i]!="factor_id")
            coord.push_back(i);
    std::size_t stage_col = 0, case_col = cols.size(); for (std::size_t i=0;i<cols.size();++i) { if (cols[i]=="stage") stage_col=i; if (cols[i]=="case_id") case_col=i; }
    const int want_stage = std::atoi(argv[2]);
    std::vector<Vector> points;
    while (std::getline(in, line)) {
        if (line.empty()) continue;
        std::stringstream row(line); std::vector<std::string> values;
        while (std::getline(row, cell, ',')) values.push_back(cell);
        if ((int)std::atoi(values[stage_col].c_str()) != want_stage) continue;
        if (argc > 5 && case_col < values.size() && values[case_col] != argv[5]) continue;
        Vector p; p.reserve(coord.size());
        for (auto i : coord) p.push_back(std::atof(values[i].c_str()));
        points.push_back(std::move(p));
    }
    Method method = Method::sequential;
    std::string m = argv[3];
    if (m=="goranov") method=Method::goranov;
    else if (m=="bulaev") method=Method::bulaev;
    else if (m=="kalev") method=Method::kalev;
    const auto start=std::chrono::steady_clock::now();
    csl::geometry::legacy_shorikov::Limits limits;
    if (argc > 4) limits.max_pivots = static_cast<std::size_t>(std::strtoull(argv[4], nullptr, 10));
    if (argc > 6) limits.max_dense_entries = static_cast<std::size_t>(std::strtoull(argv[6], nullptr, 10));
    if (argc > 7) limits.max_simplex_calls = static_cast<std::size_t>(std::strtoull(argv[7], nullptr, 10));
    if (argc > 8) limits.deadline = std::chrono::steady_clock::now() + std::chrono::seconds(std::strtoull(argv[8], nullptr, 10));
    auto outcome=csl::geometry::legacy_shorikov::reduce(points, method, limits);
    const auto ns=std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now()-start).count();
    if (auto* r=std::get_if<csl::geometry::legacy_shorikov::Result>(&outcome)) {
        std::cout << "{\"points\":" << points.size() << ",\"retained\":" << r->retained_indices.size()
                  << ",\"ns\":" << ns << ",\"pivots\":" << r->pivots
                  << ",\"simplex_calls\":" << r->simplex_calls << ",\"indices\":[";
        for (std::size_t i=0;i<r->retained_indices.size();++i) {
            if (i) std::cout << ',';
            std::cout << r->retained_indices[i];
        }
        std::cout << "]}\n";
        return 0;
    }
    const auto& s=std::get<csl::geometry::legacy_shorikov::Stopped>(outcome);
    std::cout << "{\"points\":" << points.size() << ",\"stopped\":\"" << s.message
              << "\",\"reason\":" << static_cast<int>(s.reason)
              << ",\"pivots\":" << s.pivots << ",\"simplex_calls\":" << s.simplex_calls
              << ",\"ns\":" << ns << "}\n";
    return 1;
}
