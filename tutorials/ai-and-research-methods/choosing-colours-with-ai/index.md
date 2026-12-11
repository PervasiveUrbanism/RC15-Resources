# Choosing Colours with AI

*Explore colour combinations, test them in your drawings and build a specialised ChatGPT assistant.*

[RC15 Resources](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/README.md) · [AI and research methods](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/README.md)

**Level:** Beginner  
**Software:** ChatGPT and a drawing application such as Rhino, Illustrator or QGIS  
**You will learn:** How to compare colour strategies, test palettes before applying them and develop a brief for your own colour assistant.
**Verification status (14 November 2026):** Verified in practice, as confirmed by the resource maintainer. This records practical use, not a new independent end-to-end test; software versions and verification scope have not been documented.

## Why is choosing colour so difficult?

A poor colour combination can ruin an otherwise excellent drawing. Finding colours that work together takes time, experimentation and experience.

Perhaps that is why architectural drawings often rely on familiar, restrained palettes. They are safe, but can also be rather dull.

AI offers an alternative. We can explore combinations quickly, draw on colour theory or historical collections, and compare different approaches before making a decision.

![The same colour shown against contrasting backgrounds](images/01-colour-in-context.png)

**Colour as architecture — Sauerbruch Hutton**

The work of [Sauerbruch Hutton](https://www.sauerbruchhutton.de/) shows how carefully composed colour can give a building a distinctive identity. Rather than relying on elaborate shapes, the practice often uses colour across relatively simple façade elements to create rhythm, depth and a recognisable architectural character. This does not necessarily make construction cheaper, but it demonstrates how much can be achieved through the design of surfaces.

Their [GSW Headquarters in Berlin](https://www.sauerbruchhutton.de/en/project/gsw) (1999) is a compelling example. Shades of red, orange and pink are distributed across movable sunshades, producing a façade whose appearance changes as the blinds move. At the [Museum Brandhorst in Munich](https://www.sauerbruchhutton.de/en/project/sab) (2009), coloured ceramic rods create an intricate composition that reads differently from near and far. In both cases, colour is integral to the architecture rather than a finishing touch.

<!-- Image pending: photograph of Sauerbruch Hutton's GSW Headquarters, Berlin, showing the coloured sunshades. File: images/00-sauerbruch-hutton-gsw.png. Suggested source: https://commons.wikimedia.org/wiki/File:GSW-Hochhaus-Maerz-2020.jpg . Check the image licence and include photographer, attribution and a link to the licence before adding it. -->

## 1. Where do we find colours?

Start with the purpose of your drawing. A land-use map needs clear distinctions. An architectural illustration might benefit from unexpected colours. A presentation needs a consistent visual identity. The right approach depends on what you want to communicate.

**Colour harmony** is a familiar starting point. Analogous colours sit close together on the colour wheel and tend to feel related. Complementary colours sit opposite each other and offer stronger contrast. Triadic combinations use three separated hues. None guarantees a good drawing, but each gives us a way to begin.

[Adobe Color](https://color.adobe.com/) lets you experiment with these relationships and extract colours from an image. Try sampling an architectural photograph, then adjusting the result into a palette for a drawing.

![Analogous, complementary and triadic relationships on the colour wheel](images/02-colour-relationships.png)

**Mapping data** calls for a different approach. Use categorical colours to distinguish types of things, such as residential and industrial areas. Use a sequential scale, usually progressing from light to dark, for quantities such as density. Use a diverging scale when values sit on either side of a meaningful reference point.

[ColorBrewer](https://colorbrewer2.org/#type=sequential&scheme=BuGn&n=3) is a useful reference. It offers palettes for each purpose, with filters for colour-vision accessibility, printing and photocopying. Compare a few schemes in greyscale: colours that look distinct on screen may become indistinguishable on a poor printer. [Viz Palette](https://projects.susielu.com/viz-palette) can help you check how categorical colours appear under different colour-vision simulations.

**Colour can also represent time.** In diagrams showing the movement of the sun or changing daylight conditions, a gradient can communicate the progression of a day. For example, we often use cool blue for morning, white for midday and warm orange for afternoon and evening. The gradual transition makes temporal relationships easier to read without relying entirely on labels.

The appearance of daylight changes throughout the day. Its **colour temperature**, measured in Kelvin (K), describes whether light appears warm, neutral or cool. Counterintuitively, warm orange light has a lower colour temperature (around 2,000–3,000 K), while cool blue daylight has a higher colour temperature (often above 7,000 K). Direct sunlight becomes warmer when the sun is low because its light travels through more of the atmosphere, scattering shorter blue wavelengths. The blue tones of the morning sky, the relatively neutral light around midday and the golden hues of the afternoon provide a rich palette for visualising the passage of time.

![Blue-to-white-to-orange gradient representing morning, midday and afternoon](images/06-colour-and-time.png)

**Further exploration — Perceptual colour gradients**

The way colours are blended influences the appearance of a gradient. Conventional RGB interpolation can produce dull or muddy intermediate colours, particularly between contrasting hues. Perceptual colour models such as **OKLab and OKLCH** offer alternative ways of interpolating colours, often producing smoother, more colourful transitions.

You can experiment directly in **Adobe Illustrator**. Draw a rectangle, apply a gradient and open **Window → Gradient**. In the Gradient panel, change the interpolation method from *Classic* to *Perceptual* and compare the results. Photoshop offers similar options. For computational workflows, **Grasshopper 2** supports Oklab gradients, while Python libraries such as [ColorAide](https://facelessuser.github.io/coloraide/) allow you to generate gradients in OKLCH.

These methods do not necessarily improve every gradient. In our sun-path example, the transition deliberately passes through white at midday. The objective is not always to preserve saturation, but to choose a transition that communicates the intended information.

For more information, see [Adobe's guide to perceptual gradients in Illustrator](https://helpx.adobe.com/illustrator/desktop/paint-and-fill/create-and-edit-gradients/control-perceptual-interpolation-in-gradients.html).

Sometimes a project already has colours that must stay. A proposed building might have a distinctive accent, or a landscape drawing might use an established background colour. In that case, **start with those colours** and find supporting shades rather than replacing everything.

Finally, there are **curated collections**: combinations developed through artistic judgement rather than a formula. They are especially useful when you want a drawing to have a particular character. One of our favourites comes from Japan.

## 2. Sanzo Wada: colour beyond the wheel

The Japanese artist **Sanzo Wada** developed hundreds of colour combinations in the early twentieth century. They were later republished in *A Dictionary of Color Combinations*. Some pairings are subtle; others are surprisingly bold.

You can explore them at the free [Dictionary of Color Combinations](https://colorcombinations.org/), which also provides downloadable colour data. Digital HEX values are approximations of the historical printed colours.

![Examples of colour combinations drawn from the Sanzo Wada collection](images/03-wada-combinations.png)

We have already used Wada's collection to test alternatives for an architectural map. The sea was **pink**, and we wanted to keep it. We tried different colours for buildings and ground, comparing the options before making changes to the drawing.

Some AI suggestions introduced colours outside the selected combination. That included blue, despite our instruction not to use it. The mistake was useful: AI can generate options quickly, but it does not always respect the brief.

![Urban map colour variations retaining a pink sea](images/04-wada-pink-sea-test.png)

Try this with your own map. Keep the geometry unchanged, choose one colour to preserve and ask for three palettes using Wada's collection. Compare them at the same scale. Which one brings out the information you care about? Which elements become too prominent?

For example:

> Keep the sea pink. Find a Wada combination that works with it, then suggest three variations for the buildings and ground. Don't introduce colours outside the chosen combination. Show the palette and colour values before I change the drawing.

Notice the order: **explore, compare, then apply**. You do not need to recolour your drawing after every suggestion.

## 3. A ChatGPT colour assistant

We can already make these requests in a normal ChatGPT conversation. But choosing colours is a task we repeat, often with the same requirements. A specialised assistant can make it easier to compare alternatives and retrieve usable colour values.

Our **Colour Palette Assistant** is an example of a custom ChatGPT plugin for this purpose. The idea is simple: describe the drawing, choose an approach, compare palettes and refine individual colours. It should also let us work with colours that must not change.

When designing an assistant of your own, start with a short specification rather than code:

> Help me find colour palettes for architectural drawings, maps and Rhino materials. Offer different approaches, including colour harmony, data palettes and Wada combinations. Show the colours with HEX and RGB values. Respect any colours I ask you to keep. Let me compare alternatives before applying them.

You can test this instruction in ChatGPT first. Building a dedicated plugin adds a more convenient interface, but it also requires deciding what the tool should display and how it should handle revisions.

### Reuse and adapt the Colour Palette Assistant

You can explore the files behind this example rather than starting from scratch. The [Colour Palette Assistant export](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/choosing-colours-with-ai/color-palette-assistant/README.md) contains the original plugin files and a **portable** version of its instructions and colour libraries. These are reference materials: downloading them does not install a working assistant automatically.

For the easiest experiment, open the [portable folder](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/choosing-colours-with-ai/color-palette-assistant/portable) and use the files in a ChatGPT conversation or another assistant that supports file uploads. Start with [COLOR-PALETTE-INSTRUCTIONS.txt](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/choosing-colours-with-ai/color-palette-assistant/portable/COLOR-PALETTE-INSTRUCTIONS.txt), which describes how the assistant should choose and present colours. Upload the palette JSON files you want it to consult, and optionally `color-moods.md` for the four approaches: Wada, Al Ula, Muted and Future Systems-inspired. Tell the assistant to use those uploaded files as its reference rather than inventing palette entries.

The JSON files are simply structured collections of colour values and metadata. You can open them in a text editor to inspect individual entries, change a HEX value, remove a palette or add a new one. If you adapt the data, update the instructions to match your changes, and ask the assistant to distinguish **reference colours** from newly proposed or derived alternatives. Keep any source attribution and licence information when reusing third-party colour datasets.

Try this with a copy of the files:

> Use the uploaded colour instructions and JSON references to suggest three palettes for a neighbourhood map. Keep the water colour fixed, identify the source of each reference colour and label any new colours as proposed. Explain how I could adapt the palette for another project.

The export also contains the [original plugin structure](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/choosing-colours-with-ai/color-palette-assistant/original-plugin), useful if you want to investigate manifests, instructions and bundled data in more detail. That is a more advanced route: the portable files are sufficient for experimenting with the underlying method. The portable setup has not been independently tested across different AI assistants.



![Colour Palette Assistant interface](images/05-colour-plugin-interface.png)


## 4. Colour for materials in Rhino

The same method is useful for materials. Suppose you need a colour for a **slate roof**. Pure black can look flat; a generic grey may not sit well with the rest of the model. Slate can have blue-grey, charcoal and warmer undertones.

Ask ChatGPT for several plausible shades, then compare them in the actual Rhino view:

> Suggest four restrained colours for a slate roof, from blue-grey to warm charcoal. Give me HEX and RGB values. The roof sits above pale stone façades, and the model should look diagrammatic rather than photorealistic.

![Slate roof colour variations in a Rhino model](images/08-rhino-slate-variations.png%20.png)

Keep the camera, lighting and display mode unchanged while testing. A swatch that looks right on a white page may look different on a shaded roof. Colour is only part of a material's appearance; lighting, roughness and reflections matter too.

## 5. Beyond colour: choosing fonts

Finding a good font combination can take just as much experimentation. The approach is similar: explain the purpose, ask for alternatives and compare them in context.

For an architectural submission, you might ask ChatGPT to propose three combinations from [Adobe Fonts](https://fonts.adobe.com/): one for page titles, one for headings and one for body text and captions. Ask it to show the **same sample text** in each hierarchy, including the intended sizes.

A font list is not enough. Look at the combinations on a real page, at the size you intend to print or present. The assistant can speed up the search, but you still need to judge the result.

The wider lesson is simple: AI helps us try more possibilities without committing to every one. That leaves us more time to make the design decisions that matter.

## Further reading

- [Adobe Color](https://color.adobe.com/) — colour harmony and image-based themes
- [ColorBrewer](https://colorbrewer2.org/) — colour schemes for mapping
- [Viz Palette](https://projects.susielu.com/viz-palette) — checking categorical palettes
- [Dictionary of Color Combinations](https://colorcombinations.org/) — Sanzo Wada's historic palettes and downloadable data
- Josef Albers, *Interaction of Color*
- Johannes Itten, *The Art of Color*

---


---

[View original on GitHub](https://github.com/PervasiveUrbanism/RC15-Resources/blob/main/tutorials/ai-and-research-methods/choosing-colours-with-ai/README.md)
