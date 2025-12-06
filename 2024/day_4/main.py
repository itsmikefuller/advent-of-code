import pandas as pd


class Solution:
    def __init__(self, grid_filepath: str = "day_4/word_search.txt", word_to_find: str = "XMAS"):
        self.word_search: pd.DataFrame = self.get_word_search(grid_filepath)
        self.word_to_find = word_to_find


    def get_word_search(self, filepath: str) -> pd.DataFrame:
        '''Convert the text file from filepath to a DataFrame and return it'''
        # Load word search from text file
        with open(filepath, "r") as file:
            word_search = file.read()
            self.word_search_lines = word_search.splitlines()
            self.word_search_size = len(self.word_search_lines[0])
            assert len(self.word_search_lines) == self.word_search_size

        # Instantiate DataFrame of size matching the word search
        word_search_df = pd.DataFrame(
            index=range(self.word_search_size),
            columns=range(self.word_search_size)
        )

        # Populate DataFrame
        for i, row in enumerate(self.word_search_lines):
            for j in range(self.word_search_size):
                word_search_df[i][j] = str(row[j:j+1]).upper()

        return word_search_df


    def _num_row_occurrences(self, word: str) -> int:
        '''Find the number of instances of the word in self.word_search, considering rows only'''
        word_length = len(word)
        num_word_occurrences = 0
        for _, row in self.word_search.iterrows():
            for start_idx in range(self.word_search_size - word_length + 1):
                # Check each character in turn, exiting loop at first instance of invalid character in word
                for char_idx in range(word_length):
                    correct_word = (row[start_idx + char_idx] == word[char_idx])
                    if not correct_word: 
                        break
                    elif (char_idx + 1) == word_length:
                        print(f"Word found! {row[start_idx : start_idx + char_idx]}")
                        num_word_occurrences += 1
        return num_word_occurrences


    # def _num_southeast_diagonal_occurrences(self, matrix: pd.DataFrame) -> int:
    #     '''Return the greatest product of k adjacent numbers in a matrix (diagonally
    #     only), where k = length. Considers only "southeast" diagonals, where both row and 
    #     column indices increase from a starting point, e.g. (i, j), (i+1, j+1), (i+2, j+2)...'''
    #     greatest_diag_product: int = 0
    #     greatest_product_components: list[int] = []
    #     for i in range(self.grid_size - self.length + 1):
    #         for j in range(self.grid_size - self.length + 1):
    #             product = prod(matrix.iloc[i+k][j+k] for k in range(self.length))
    #             if product > greatest_diag_product:
    #                 greatest_diag_product = product
    #                 greatest_product_components = [matrix.iloc[i+k][j+k] for k in range(self.length)]
    #     print(greatest_product_components)
    #     return greatest_diag_product


    def num_occurrences(self) -> int:
        '''Return the greatest product of k adjacent numbers in a square matrix (horizontally,
        vertically, or diagonally), where k = length'''
        
        # Rows
        num_row_occurrences = self._num_row_occurrences(self.word_to_find)
        num_row_occurrences += self._num_row_occurrences(self.word_to_find[::-1])
        print(f"Number of row occurrences: {num_row_occurrences}")
        
        # Cols
        self.word_search = self.word_search.transpose()
        num_col_occurrences = self._num_row_occurrences(self.word_to_find)
        num_col_occurrences += self._num_row_occurrences(self.word_to_find[::-1])
        print(f"Number of col occurrences: {num_col_occurrences}")
        
        # # "Southeast" diagonal products: find maximum diagonal product where row/col indices increase
        # max_southeast_diag_product = self._num_southeast_diagonal_occurrences(matrix=self.matrix)
        # print(f"Greatest southeast diag product: {max_southeast_diag_product}")

        # # "Southwest" diagonal products: reverse rows of matrix and re-run southeast product function
        # max_southwest_diag_product = self._num_southeast_diagonal_occurrences(matrix=self.matrix.iloc[::-1])
        # print(f"Greatest southwest diag product: {max_southwest_diag_product}")

        return sum([num_row_occurrences, num_col_occurrences])


if __name__ == "__main__":
    solution = Solution()
    solution.num_occurrences()