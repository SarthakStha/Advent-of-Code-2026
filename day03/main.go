package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

func checkForSquares(grid [][]string, m, n, i, j int) int {
	noOfSquares := 0

	for x := i; x < m; x++ {
		for y := j + 1; y < n; y++ {
			if grid[x][y] == "#" {
				x_offset := x - i
				y_offset := y - j

				if (i+y_offset < m && j-x_offset >= 0 && grid[i+y_offset][j-x_offset] == "#") &&
					(x+y_offset < m && y-x_offset >= 0 && grid[x+y_offset][y-x_offset] == "#") {
					noOfSquares++
				}
			}
		}
	}
	return noOfSquares
}

func main() {
	if len(os.Args) < 2 {
		log.Fatalf("Insufficient number of arguments need atleast 1 <input_filepath>")
	}

	rawData, err := os.ReadFile(os.Args[1])
	if err != nil {
		log.Fatalf("Error while trying to read the file: %s", err)
	}

	lines := strings.Split(string(rawData), "\n")
	// len(lines) - 1. Becuase os.ReadFile() has an extra new line to indicate the end of file.
	inputData := make([]([]string), len(lines)-1)
	for i := range len(lines) - 1 {
		inputData[i] = strings.Split(lines[i], "")
	}

	m := len(inputData)
	n := len(inputData[0])
	result := 0

	for i := range int(m) {
		for j := range int(n) {
			if inputData[i][j] == "#" {
				result += checkForSquares(inputData, m, n, i, j)
			}
		}
	}

	fmt.Printf("Result: %d\n", result)
}
