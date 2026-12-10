
def modify(observation, special_char):
        """
        Replace spaces between first and last quotation marks
        on each line with a supplied "special" character.
        """
        
        if not isinstance(observation, str):
            raise TypeError("Observation must be a string")

        modified_lines = []

        for line in observation.splitlines(keepends=True):
            quote_positions = [
                i for i, char in enumerate(line)
                if char in ("'", '"')
            ]

            if len(quote_positions) < 2:
                modified_lines.append(line)
                continue

            first_quote = quote_positions[0]
            last_quote = quote_positions[-1]

            mod_line = (
                line[:first_quote + 1] +
                line[first_quote + 1:last_quote].replace(" ", special_char) +
                line[last_quote:]
            )

            modified_lines.append(mod_line)

        return "".join(modified_lines)
