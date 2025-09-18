// Serge Novikov 9/15/2025 Lab 3

#define CATCH_CONFIG_MAIN
#include "catch.hpp"
#include <iostream>
#include <fstream>
#include <vector>
#include <map>
#include <string>
using namespace std;

// Naive recursive Hofstadter G
int naiveG(int n) {
    if (n == 0) return 0;
    return n - naiveG(naiveG(n - 1));
}

// Improved, with memory, Hofstadter G
int memoryGHelper(int n, map<int,int> &memory) {
    if (n == 0) return 0;
    if (memory.find(n) != memory.end()) return memory[n];
    int val = n - memoryGHelper(memoryGHelper(n - 1, memory), memory);
    memory[n] = val;
    return val;
}

int memoryG(int n) {
    map<int,int> memory;
    return memoryGHelper(n, memory);
}

// Input
const vector<int> nValues = {0,1,2,3,4,5,6,10,15,20,25,30,50};

int main(int argc, char* argv[]) {
    // PowerShell output
    for (int n : nValues) cout << "memoryG(" << n << ") == " << memoryG(n) << endl;
for (int n : nValues) cout << "naiveG(" << n << ") == " << naiveG(n) << endl;

    // File output
    ofstream outFile("catch_g_results.txt");
    if (!outFile.is_open()) return 1;
    streambuf* oldCout = cout.rdbuf();
    cout.rdbuf(outFile.rdbuf());

    int result = Catch::Session().run(argc, argv);

    cout.rdbuf(oldCout);  // PowerShell again
    outFile.close();

    return result;
}

// Catch2 BENCHMARKS
TEST_CASE("naiveG", "[benchmark]") {
    for (int n : nValues) {
        string name = "naiveG n=" + to_string(n);
        BENCHMARK(name.c_str()) { return naiveG(n); };
    }
}

TEST_CASE("memoryG", "[benchmark]") {
    for (int n : nValues) {
        string name = "memoryG n=" + to_string(n);
        BENCHMARK(name.c_str()) { return memoryG(n); };
    }
}

// Output test
TEST_CASE("example_outputs") {
    REQUIRE(naiveG(0) == 0);
    REQUIRE(naiveG(1) == 1);
    REQUIRE(naiveG(2) == 1);
    REQUIRE(naiveG(3) == 2);
    REQUIRE(naiveG(4) == 3);
    REQUIRE(naiveG(5) == 3);
    REQUIRE(naiveG(6) == 4);
    REQUIRE(naiveG(10) == 6);
    REQUIRE(naiveG(15) == 9);
    REQUIRE(naiveG(20) == 12);
	REQUIRE(naiveG(25) == 16);
    REQUIRE(naiveG(30) == 19);
    REQUIRE(naiveG(50) == 31);
}