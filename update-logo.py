#!/usr/bin/env python3
import os
import re

layout_file = r"c:\MicroTools\onlinepdfcompress.com\dir\src\layouts\Layout.astro"

# Read the file
with open(layout_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Pattern to find the logo in header (lines 68-71)
header_pattern = r'(<a href="/" class="flex items-center gap-2">\s*<div class="w-8 h-8 gradient-preview rounded-lg flex items-center justify-center">\s*<span class="text-on-primary font-bold text-sm">PDF</span>\s*</div>\s*<span class="text-display-sm font-semibold text-ink">PDF Compressor Ai</span>\s*</a>)'

# Pattern to find the logo in footer (line 106)
footer_pattern = r'(<div class="w-8 h-8 gradient-preview rounded-lg flex items-center justify-center">\s*<span class="text-on-primary font-bold text-sm">PDF</span>\s*</div>\s*<span class="text-display-sm font-semibold text-ink">PDF Compressor Ai</span>)'

# Replacement for header
header_replacement = '''<a href="/" class="flex items-center gap-2">
								<img src="/spg-logo-simple.svg" alt="PDF Compressor Ai" class="w-8 h-8" />
								<span class="text-display-sm font-semibold text-ink">PDF Compressor Ai</span>
							</a>'''

# Replacement for footer (just the logo part)
footer_replacement = '''<img src="/spg-logo-simple.svg" alt="PDF Compressor Ai" class="w-8 h-8" />
						<span class="text-display-sm font-semibold text-ink">PDF Compressor Ai</span>'''

# Replace header logo
content = re.sub(header_pattern, header_replacement, content, flags=re.DOTALL)

# Replace footer logo
content = re.sub(footer_pattern, footer_replacement, content, flags=re.DOTALL)

# Write back
with open(layout_file, 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated layout file with SPG logos")