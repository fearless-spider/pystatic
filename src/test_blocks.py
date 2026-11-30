import unittest

from blocks import BlockType, block_to_block_type


class TestBlocks(unittest.TestCase):
    def test_block_to_block_type_heading(self):
        self.assertEqual(block_to_block_type("# heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### heading 6"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("####### too many"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("#no space"), BlockType.PARAGRAPH)

    def test_block_to_block_type_code(self):
        block = "```\nprint('hello')\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)
        self.assertEqual(block_to_block_type("```inline```"), BlockType.PARAGRAPH)

    def test_block_to_block_type_quote(self):
        block = "> quote line 1\n>quote line 2"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)
        self.assertEqual(
            block_to_block_type("> line 1\nnot a quote"), BlockType.PARAGRAPH
        )

    def test_block_to_block_type_unordered_list(self):
        block = "- item 1\n- item 2\n- item 3"
        self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)
        self.assertEqual(
            block_to_block_type("- item 1\n-missing space"), BlockType.PARAGRAPH
        )

    def test_block_to_block_type_ordered_list(self):
        block = "1. first\n2. second\n3. third"
        self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)
        self.assertEqual(
            block_to_block_type("1. first\n3. skipped two"), BlockType.PARAGRAPH
        )
        self.assertEqual(block_to_block_type("2. starts at two"), BlockType.PARAGRAPH)

    def test_block_to_block_type_paragraph(self):
        block = "Just a normal paragraph\nwith two lines."
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
