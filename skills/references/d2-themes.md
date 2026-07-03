# D2 Themes Reference

D2 supports 8 built-in themes for different visual styles.

## Usage

```bash
# Apply theme with -t flag
d2 -t <theme-name> input.d2 output.svg

# Examples
d2 -t dark input.d2 output.svg
d2 -t neutral input.d2 output.svg
```

## Available Themes

### 1. default
Standard theme with light background and clear contrast.

**Best for:** General purpose diagrams, documentation

### 2. neutral
Minimalist design with muted colors.

**Best for:** Professional presentations, reports

### 3. mint
Fresh green-based color scheme.

**Best for:** Environmental, health, or growth-related topics

### 4. sunset
Warm orange and red tones.

**Best for:** Attention-grabbing diagrams, warnings

### 5. dark
Dark background with light text.

**Best for:** Dark mode UIs, presentations with dark backgrounds

### 6. forest
Green and earth-tone palette.

**Best for:** Nature-related topics, organic processes

### 7. cool
Blue and purple based colors.

**Best for:** Technical diagrams, cloud architecture

### 8. warm
Red, orange, and yellow tones.

**Best for:** Energetic presentations, creative topics

## Theme Comparison

| Theme | BG Color | Primary | Secondary | Use Case |
|-------|----------|----------|-----------|----------|
| default | White | Blue | Gray | General |
| neutral | Off-white | Gray | Blue | Professional |
| mint | Light green | Green | Teal | Fresh, modern |
| sunset | Light orange | Orange | Red | Bold, warm |
| dark | Dark gray | Cyan | White | Dark mode |
| forest | Light green | Green | Brown | Natural |
| cool | Light blue | Blue | Purple | Technical |
| warm | Light yellow | Orange | Red | Creative |

## Custom Styling

Override theme defaults with inline styles:

```d2
styled_node: {
  label: "Custom Style"
  style: {
    fill: "#ff6b6b"
    stroke: "#ee5a52"
    stroke-width: 3
    font-size: 16
    font-color: "white"
    shadow: true
  }
}
```

## Examples

### Default Theme
```d2
title: Default Theme Example
node1 -> node2: "connection"
```

### Dark Theme
```bash
d2 -t dark input.d2 output.svg
```

### Custom with Theme
```d2
title: Custom Styled Diagram {
  style: {
    fill: "#1a1a2e"
    stroke: "#16213e"
  }
  
  node1: {
    label: "Styled Node"
    style.fill: "#0f3460"
    style.stroke: "#533483"
  }
}
```

## Tips

1. **Match audience:** Use `neutral` or `default` for business, `sunset` or `mint` for creative audiences
2. **Consider medium:** `dark` theme works best for dark-background presentations
3. **Test readability:** Always preview before finalizing
4. **Combine with shapes:** Themes work with all shape types (square, circle, cylinder, etc.)
