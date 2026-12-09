# Arabic PDF Readability Check

## Write clear Arabic

- Write the text in simple standard Arabic that the reader can follow without specialist terms.

- Keep each script line to one short sentence so the reader can scan it quickly.

- Choose words with clear separation in the rendered output and avoid dense phrasing.

## Build the PDF for legibility

- Select a large legible Arabic font that renders connected letters cleanly.

- Use wide word spacing and wide line spacing so words do not run together.

- Keep lines short and leave generous margins on every page.

- Keep an editable source file so you can revise the layout without rebuilding the text.

## Verify every page visually

- Render each page of the PDF to an image before delivery.

- Read each rendered page with `muse.read` and check font size, spacing and letter connection.

- Compare the rendered text with the source and fix any page where words join or shrink.

- Repeat the visual check after each fix until every page passes.

## Deliver and iterate

- Deliver the PDF only after every page passes the visual check.

- State what you checked in the delivery message without repeating the full text.

- Revise and recheck the file when the user reports unclear text.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer an editable document alongside the PDF when the reader needs to reuse the text.

- Use a larger page format or fewer words per page when legibility and density conflict.
