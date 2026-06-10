class SendMoreMoneySolver:
	def __init__(self):
		self.solution = None

	def solve(self):
		assignments = {}
		used_digits = set()
		carry = 0

		if self._solve_column(0, carry, assignments, used_digits):
			self.solution = assignments.copy()
			return self.solution

		return None

	def _solve_column(self, column, carry, assignments, used_digits):
		if column == 4:
			if carry == 0:
				return False

			m_digit = assignments.get("M")
			if m_digit is not None:
				return m_digit == carry and self._build_numbers(assignments) is not None

			if carry in used_digits or carry == 0:
				return False

			assignments["M"] = carry
			used_digits.add(carry)

			if self._build_numbers(assignments) is not None:
				return True

			used_digits.remove(carry)
			del assignments["M"]
			return False

		if column == 0:
			return self._assign_sum("D", "E", "Y", carry, assignments, used_digits, column)
		if column == 1:
			return self._assign_sum("N", "R", "E", carry, assignments, used_digits, column)
		if column == 2:
			return self._assign_sum("E", "O", "N", carry, assignments, used_digits, column)
		return self._assign_sum("S", "M", "O", carry, assignments, used_digits, column)

	def _assign_sum(self, left1, left2, result, carry, assignments, used_digits, column):
		for value1, created1 in self._candidate_digits(left1, assignments, used_digits):
			if created1:
				assignments[left1] = value1
				used_digits.add(value1)

			for value2, created2 in self._candidate_digits(left2, assignments, used_digits):
				if created2:
					assignments[left2] = value2
					used_digits.add(value2)

				total = value1 + value2 + carry
				result_digit = total % 10
				next_carry = total // 10

				current_result = assignments.get(result)
				if current_result is None:
					if result_digit not in used_digits and not self._is_leading_zero(result, result_digit):
						assignments[result] = result_digit
						used_digits.add(result_digit)

						if self._solve_column(column + 1, next_carry, assignments, used_digits):
							return True

						used_digits.remove(result_digit)
						del assignments[result]
				elif current_result == result_digit:
					if self._solve_column(column + 1, next_carry, assignments, used_digits):
						return True

				if created2:
					used_digits.remove(value2)
					del assignments[left2]

			if created1:
				used_digits.remove(value1)
				del assignments[left1]

		return False

	def _candidate_digits(self, letter, assignments, used_digits):
		existing_value = assignments.get(letter)
		if existing_value is not None:
			return [(existing_value, False)]

		digits = []
		for digit in range(10):
			if digit in used_digits or self._is_leading_zero(letter, digit):
				continue
			digits.append((digit, True))

		return digits

	def _is_leading_zero(self, letter, digit):
		return letter in {"S", "M"} and digit == 0

	def _build_numbers(self, assignments):
		required_letters = {"S", "E", "N", "D", "M", "O", "R", "Y"}
		if not required_letters.issubset(assignments):
			return None

		send = (
			assignments["S"] * 1000
			+ assignments["E"] * 100
			+ assignments["N"] * 10
			+ assignments["D"]
		)
		more = (
			assignments["M"] * 1000
			+ assignments["O"] * 100
			+ assignments["R"] * 10
			+ assignments["E"]
		)
		money = (
			assignments["M"] * 10000
			+ assignments["O"] * 1000
			+ assignments["N"] * 100
			+ assignments["E"] * 10
			+ assignments["Y"]
		)

		if send + more == money:
			return send, more, money

		return None


def print_solution(solution):
	print("Cryptarithmetic Problem: SEND + MORE = MONEY")
	print("=" * 60)

	if solution is None:
		print("No solution found.")
		return

	send = (
		solution["S"] * 1000
		+ solution["E"] * 100
		+ solution["N"] * 10
		+ solution["D"]
	)
	more = (
		solution["M"] * 1000
		+ solution["O"] * 100
		+ solution["R"] * 10
		+ solution["E"]
	)
	money = (
		solution["M"] * 10000
		+ solution["O"] * 1000
		+ solution["N"] * 100
		+ solution["E"] * 10
		+ solution["Y"]
	)

	print("Letter to digit mapping:")
	for letter in sorted(solution):
		print(f"{letter} = {solution[letter]}")

	print("\nVerification:")
	print(f"  SEND  = {send}")
	print(f"  MORE  = {more}")
	print(f"  MONEY = {money}")
	print(f"\n  {send} + {more} = {money}")


def main():
	solver = SendMoreMoneySolver()
	solution = solver.solve()
	print_solution(solution)


if __name__ == "__main__":
	main()
