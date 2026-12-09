
def modify(og_prompt, add_instruction):
        if not add_instruction:
            return og_prompt

        return og_prompt + "\n\n" + add_instruction
