-- Multiverse v2 paper: let long file paths in inline code break across lines in the PDF (LaTeX output only).
-- Inline code without backslashes, % or # becomes \nolinkurl{...} (xurl allows a break after any character).
-- The text shown is unchanged; everything else is left to pandoc.
function Code(el)
  if FORMAT:match('latex') then
    local t = el.text
    if not t:find('[\\%%#]') then
      local opens = select(2, t:gsub('{', ''))
      local closes = select(2, t:gsub('}', ''))
      if opens == closes then
        return pandoc.RawInline('latex', '\\nolinkurl{' .. t .. '}')
      end
    end
  end
end
