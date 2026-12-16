---
title: "KX_FontObject"
description: "Range.types.KX_FontObject class reference"
---

Base class: [`KX_GameObject`](../kx_gameobject/)



A Font object.

```python

# Display a message about the exit key using a Font object.
import Range

co = Range.logic.getCurrentController()
font = co.owner

exit_key = Range.events.EventToString(Range.logic.getExitKey())

if exit_key.endswith("KEY"):
    exit_key = exit_key[:-3]

font.text = "Press key '%s' to quit the game." % exit_key
```

```python

# Show the score stored in a game property.
import Range

font = Range.logic.getCurrentController().owner
font.text = "Score: %d" % font["score"]
```

```python

# Center the text on the X axis, using its current width.
import Range

font = Range.logic.getCurrentController().owner
font.text = "Game Over"
font.localPosition.x = -font.dimensions.x / 2
```

```python

# Reveal the text one letter at a time. Run it every frame (Always sensor with True Pulse).
import Range

font = Range.logic.getCurrentController().owner

if font.visibleCharacters < font.characterCount:
    font.visibleCharacters += 1
```

```python

# Add a dark shadow behind the text.
import Range

font = Range.logic.getCurrentController().owner
font.useShadows = True
font.shadowColor = [0.0, 0.0, 0.0, 0.8]
font.shadowOffset = [0.02, -0.02]
```

### text

The text displayed by this Font object.

**Type:** string

### resolution

The resolution of the font police.

:::caution
High resolution can use a lot of memory and may crash.
:::

**Type:** float (0.1 to 50.0)

### size

The size (scale factor) of the font object, scaled from font object origin (affects text resolution).

:::caution
High size can use a lot of memory and may crash.
:::

**Type:** float (0.0001 to 40.0)

### dimensions

The size (width and height) of the current text in Blender Units.

**Type:** `mathutils.Vector`

### useShadows

Draws a shadow behind the text.

**Type:** boolean

### shadowOffset

Offset of the shadow.

**Type:** tuple of 2 floats

### shadowColor

RGBA color of the shadow.

**Type:** tuple of 4 floats

### font

Name of the font in the game file. Setting an unknown name raises ValueError.

**Type:** string or None

### atlas

Name of the text data that holds a bitmap atlas. An empty name uses the object's own text data. Setting an unknown name raises ValueError.

**Type:** string or None

### translationKey

Translation key; the text is translated again at the next draw.

**Type:** string

### useLanguageFont

Use the font of the current language.

**Type:** boolean

### textBox

Size of the text box. Negative values count as 0.

**Type:** tuple of 2 floats

### page

Current page of the text in the box.

**Type:** int

### visibleCharacters

Number of characters shown, -1 for all.

**Type:** int

### lines

The lines of the text after wrapping (read-only).

**Type:** list of strings (read only)

### pageCount

Number of pages (read-only).

**Type:** int (read only)

### characterCount

Number of characters on the current page (read-only).

**Type:** int (read only)

