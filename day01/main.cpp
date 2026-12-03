#include <fstream>
#include <iostream>
#include <queue>
#include <unordered_map>

const std::string TEST_FILEPATH = "test_input.txt";
const std::string FINAL_FILEPATH = "final_input.txt";

int get_top_three(std::vector<int>& num_list, bool reverse) {
	std::unordered_map<int, int> freq_count;
	for ( const int& num : num_list) {
		freq_count[num]++;
	}

	const int base { reverse ? 1 : -1 };
	// Default behaviour is a max heap
	std::priority_queue<std::pair<int, int>> pq;
	for (const auto& p : freq_count) {
		pq.push({base * p.second, p.first});
		if ( pq.size() > 3 ) {
      			pq.pop();
		}
	}

	int res { 1 };
	while ( !pq.empty() ) {
		const auto [ count, val ] = pq.top();
		res *= val;
		pq.pop();
	}

	return res;
}

int main(int argc, char* argv[]) {
	if ( argc < 2) {
		std::cout << "Insufficient number of arguments, need atleast 1 <file_path>" << "\n";
	}

	std::ifstream ifs { argv[1] };
	if (!ifs) {
		std::cout << "Unable to read the file\n";
		return 1;
	}

	std::vector<int> num_list;
	std::string tmp;
	while(std::getline(ifs, tmp)) {
		num_list.push_back(std::stoi(tmp));
	}

	bool reverse { false };
	if ( argc >= 3 && strcmp(argv[2], "reverse") == 0 ) {
		reverse = true;
	}
	std::cout << "Result : " << get_top_three(num_list, reverse) << "\n";
	
	return 0;
}
