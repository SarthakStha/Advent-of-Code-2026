package main

import (
	"fmt"
	"log"
	"os"
	"slices"
	"strings"
)

func optimize_input(inputs []string) {
	optimized_lookup := map[string]int{
		"r": 1,
		"v": 2,
		"b": 3,
		"g": 4,
		"y": 5,
		"o": 6,
	}

	slices.SortFunc(inputs, func(a string, b string) int {
		return optimized_lookup[a] - optimized_lookup[b]
	})
}

func main() {
	if len(os.Args) < 2 {
		log.Fatal("Insufficient number of argument need atleast 1 <input_filepath>")
	}

	raw_input, err := os.ReadFile(os.Args[1])
	if err != nil {
		log.Fatalf("Error while opening the file: %s", err)
	}

	pos_lookup := map[string]int{
		"r": 1,
		"o": 2,
		"y": 3,
		"g": 4,
		"b": 5,
		"v": 6,
	}
	direction_inputs := strings.Split(strings.Trim(string(raw_input), "\n"), "")
	optimize_input(direction_inputs)
	fmt.Println(direction_inputs)

	res := 0
	src := "r"
	for _, dst := range direction_inputs {
		if src == dst {
			res += 6
			continue
		}

		if pos_lookup[src] < pos_lookup[dst] {
			res += (pos_lookup[dst] - pos_lookup[src])
		} else {
			res += 6 - (pos_lookup[src] - pos_lookup[dst])
		}
		src = dst
	}

	fmt.Printf("Result: %d\n", res)
}
