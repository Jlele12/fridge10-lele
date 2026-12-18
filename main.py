#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For (u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054).

The entry text is fixed: no network, no randomness, every run writes the
same bytes so both graded runs match exactly.
"""
import pathlib

LINE = (
'''
My fridge started leaving sticky notes: We need to talk about the 2 a.m. cheese. Again. - Management.
'''
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
