<div align="center">

<img src="assets/banner.svg" width="100%" alt="CAHTEH — ahoy, welcome aboard">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ship-night.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/ship-day.svg">
  <img src="assets/ship-day.svg" width="100%" alt="A sailing ship riding the waves">
</picture>

<sub>↑ animated SVG · switch GitHub between light &amp; dark mode and the voyage goes from dusk to night</sub>

<br><br>

<a href="https://github.com/cahteh/cahteh/issues/new?title=%E2%9A%91+signal+flag+C&body=You+hoisted+flag+C!"><img src="assets/flag-C.svg" width="78" alt="signal flag C"></a><a href="https://github.com/cahteh/cahteh/issues/new?title=%E2%9A%91+signal+flag+A&body=You+hoisted+flag+A!"><img src="assets/flag-A.svg" width="78" alt="signal flag A"></a><a href="https://github.com/cahteh/cahteh/issues/new?title=%E2%9A%91+signal+flag+H&body=You+hoisted+flag+H!"><img src="assets/flag-H.svg" width="78" alt="signal flag H"></a><a href="https://github.com/cahteh/cahteh/issues/new?title=%E2%9A%91+signal+flag+T&body=You+hoisted+flag+T!"><img src="assets/flag-T.svg" width="78" alt="signal flag T"></a><a href="https://github.com/cahteh/cahteh/issues/new?title=%E2%9A%91+signal+flag+E&body=You+hoisted+flag+E!"><img src="assets/flag-E.svg" width="78" alt="signal flag E"></a><a href="https://github.com/cahteh/cahteh/issues/new?title=%E2%9A%91+signal+flag+H&body=You+hoisted+flag+H!"><img src="assets/flag-H.svg" width="78" alt="signal flag H"></a>

<sub>↑ my name in international maritime signal flags · each one is a link, click to hoist it</sub>

<img src="assets/divider.svg" width="100%" alt="">

</div>

> [!TIP]
> Red sky at night, sailor's delight.

> [!WARNING]
> Here be dragons. Beyond this line the README gets experimental.

### ⚓ The ship's manifest

| Cargo | Qty | Status |
|:--|:-:|--:|
| 🧭 Compass | 1 | ✅ calibrated |
| 🗺️ Charts | 12 | 🟡 mostly accurate |
| 🍾 Rum | ∞ | ⚠️ suspiciously low |

- [x] Hoist the sails
- [x] Swab the deck
- [ ] Find the treasure

### 📈 What's in the hold

```mermaid
pie showData
    title Cargo by weight
    "Rope" : 35
    "Hardtack" : 25
    "Cannonballs" : 30
    "Secret treasure" : 10
```

### 🗺️ The route

```mermaid
flowchart LR
    A[⚓ Harbour] -->|fair winds| B((🌊 Open sea))
    B -->|storm!| C{⛈️ Squall}
    C -->|ride it out| D[🏝️ Island]
    C -.->|abandon ship| E[🦈 ...]
    D --> F[💰 Treasure]
```

### 🧮 How fast can she go?

A displacement hull tops out around

$$v_{\text{hull}} \approx 1.34\sqrt{L_{\text{wl}}}$$

knots, where $L_{\text{wl}}$ is the waterline length in feet.

### 🌍 Where we sailed

```geojson
{
  "type": "FeatureCollection",
  "features": [
    { "type": "Feature", "properties": { "name": "The crossing" },
      "geometry": { "type": "LineString", "coordinates": [
        [-9.14, 38.71], [-16.9, 32.65], [-25.67, 37.74], [-45.0, 28.0], [-61.0, 18.0], [-64.75, 32.3]
      ] } },
    { "type": "Feature", "properties": { "name": "Lisbon — set sail" },
      "geometry": { "type": "Point", "coordinates": [-9.14, 38.71] } },
    { "type": "Feature", "properties": { "name": "Bermuda — landfall" },
      "geometry": { "type": "Point", "coordinates": [-64.75, 32.3] } }
  ]
}
```

### ⛵ The model in the bottle

Drag to spin it 👇

```stl
solid boat
facet normal 0.0000 -0.8064 -0.5914
 outer loop
  vertex -8.000 -1.000 0.000
  vertex 5.000 -1.000 0.000
  vertex 6.000 -3.200 3.000
 endloop
endfacet
facet normal -0.0104 -0.8288 -0.5594
 outer loop
  vertex -8.000 -1.000 0.000
  vertex 6.000 -3.200 3.000
  vertex -10.000 -3.000 3.000
 endloop
endfacet
facet normal 0.2357 -0.9428 -0.2357
 outer loop
  vertex 5.000 -1.000 0.000
  vertex 9.000 0.000 0.000
  vertex 12.000 0.000 3.000
 endloop
endfacet
facet normal 0.3668 -0.6877 -0.6266
 outer loop
  vertex 5.000 -1.000 0.000
  vertex 12.000 0.000 3.000
  vertex 6.000 -3.200 3.000
 endloop
endfacet
facet normal 0.1901 0.7604 -0.6210
 outer loop
  vertex 9.000 0.000 0.000
  vertex 5.000 1.000 0.000
  vertex 6.000 3.200 3.000
 endloop
endfacet
facet normal 0.4258 0.7984 -0.4258
 outer loop
  vertex 9.000 0.000 0.000
  vertex 6.000 3.200 3.000
  vertex 12.000 0.000 3.000
 endloop
endfacet
facet normal 0.0000 0.8321 -0.5547
 outer loop
  vertex 5.000 1.000 0.000
  vertex -8.000 1.000 0.000
  vertex -10.000 3.000 3.000
 endloop
endfacet
facet normal -0.0101 0.8080 -0.5891
 outer loop
  vertex 5.000 1.000 0.000
  vertex -10.000 3.000 3.000
  vertex 6.000 3.200 3.000
 endloop
endfacet
facet normal -0.8321 0.0000 -0.5547
 outer loop
  vertex -8.000 1.000 0.000
  vertex -8.000 -1.000 0.000
  vertex -10.000 -3.000 3.000
 endloop
endfacet
facet normal -0.8321 0.0000 -0.5547
 outer loop
  vertex -8.000 1.000 0.000
  vertex -10.000 -3.000 3.000
  vertex -10.000 3.000 3.000
 endloop
endfacet
facet normal -0.0000 0.0000 1.0000
 outer loop
  vertex -10.000 -3.000 3.000
  vertex 6.000 -3.200 3.000
  vertex 12.000 0.000 3.000
 endloop
endfacet
facet normal 0.0000 0.0000 -1.0000
 outer loop
  vertex -8.000 -1.000 0.000
  vertex 9.000 0.000 0.000
  vertex 5.000 -1.000 0.000
 endloop
endfacet
facet normal 0.0000 0.0000 1.0000
 outer loop
  vertex -10.000 -3.000 3.000
  vertex 12.000 0.000 3.000
  vertex 6.000 3.200 3.000
 endloop
endfacet
facet normal 0.0000 0.0000 -1.0000
 outer loop
  vertex -8.000 -1.000 0.000
  vertex 5.000 1.000 0.000
  vertex 9.000 0.000 0.000
 endloop
endfacet
facet normal 0.0000 0.0000 1.0000
 outer loop
  vertex -10.000 -3.000 3.000
  vertex 6.000 3.200 3.000
  vertex -10.000 3.000 3.000
 endloop
endfacet
facet normal 0.0000 0.0000 -1.0000
 outer loop
  vertex -8.000 -1.000 0.000
  vertex -8.000 1.000 0.000
  vertex 5.000 1.000 0.000
 endloop
endfacet
facet normal 0.0000 0.0000 -1.0000
 outer loop
  vertex -0.400 -0.400 3.000
  vertex -0.400 0.400 3.000
  vertex 0.400 0.400 3.000
 endloop
endfacet
facet normal 0.0000 0.0000 -1.0000
 outer loop
  vertex -0.400 -0.400 3.000
  vertex 0.400 0.400 3.000
  vertex 0.400 -0.400 3.000
 endloop
endfacet
facet normal 0.0000 0.0000 1.0000
 outer loop
  vertex -0.400 -0.400 17.000
  vertex 0.400 -0.400 17.000
  vertex 0.400 0.400 17.000
 endloop
endfacet
facet normal 0.0000 0.0000 1.0000
 outer loop
  vertex -0.400 -0.400 17.000
  vertex 0.400 0.400 17.000
  vertex -0.400 0.400 17.000
 endloop
endfacet
facet normal 0.0000 -1.0000 0.0000
 outer loop
  vertex -0.400 -0.400 3.000
  vertex 0.400 -0.400 3.000
  vertex 0.400 -0.400 17.000
 endloop
endfacet
facet normal 0.0000 -1.0000 0.0000
 outer loop
  vertex -0.400 -0.400 3.000
  vertex 0.400 -0.400 17.000
  vertex -0.400 -0.400 17.000
 endloop
endfacet
facet normal 1.0000 0.0000 0.0000
 outer loop
  vertex 0.400 -0.400 3.000
  vertex 0.400 0.400 3.000
  vertex 0.400 0.400 17.000
 endloop
endfacet
facet normal 1.0000 0.0000 0.0000
 outer loop
  vertex 0.400 -0.400 3.000
  vertex 0.400 0.400 17.000
  vertex 0.400 -0.400 17.000
 endloop
endfacet
facet normal 0.0000 1.0000 0.0000
 outer loop
  vertex 0.400 0.400 3.000
  vertex -0.400 0.400 3.000
  vertex -0.400 0.400 17.000
 endloop
endfacet
facet normal 0.0000 1.0000 -0.0000
 outer loop
  vertex 0.400 0.400 3.000
  vertex -0.400 0.400 17.000
  vertex 0.400 0.400 17.000
 endloop
endfacet
facet normal -1.0000 0.0000 0.0000
 outer loop
  vertex -0.400 0.400 3.000
  vertex -0.400 -0.400 3.000
  vertex -0.400 -0.400 17.000
 endloop
endfacet
facet normal -1.0000 0.0000 0.0000
 outer loop
  vertex -0.400 0.400 3.000
  vertex -0.400 -0.400 17.000
  vertex -0.400 0.400 17.000
 endloop
endfacet
facet normal 0.0000 0.0000 -1.0000
 outer loop
  vertex -7.000 -0.300 3.000
  vertex -7.000 0.300 3.000
  vertex -6.400 0.300 3.000
 endloop
endfacet
facet normal 0.0000 0.0000 -1.0000
 outer loop
  vertex -7.000 -0.300 3.000
  vertex -6.400 0.300 3.000
  vertex -6.400 -0.300 3.000
 endloop
endfacet
facet normal 0.0000 0.0000 1.0000
 outer loop
  vertex -7.000 -0.300 11.000
  vertex -6.400 -0.300 11.000
  vertex -6.400 0.300 11.000
 endloop
endfacet
facet normal 0.0000 0.0000 1.0000
 outer loop
  vertex -7.000 -0.300 11.000
  vertex -6.400 0.300 11.000
  vertex -7.000 0.300 11.000
 endloop
endfacet
facet normal 0.0000 -1.0000 0.0000
 outer loop
  vertex -7.000 -0.300 3.000
  vertex -6.400 -0.300 3.000
  vertex -6.400 -0.300 11.000
 endloop
endfacet
facet normal 0.0000 -1.0000 0.0000
 outer loop
  vertex -7.000 -0.300 3.000
  vertex -6.400 -0.300 11.000
  vertex -7.000 -0.300 11.000
 endloop
endfacet
facet normal 1.0000 0.0000 0.0000
 outer loop
  vertex -6.400 -0.300 3.000
  vertex -6.400 0.300 3.000
  vertex -6.400 0.300 11.000
 endloop
endfacet
facet normal 1.0000 0.0000 0.0000
 outer loop
  vertex -6.400 -0.300 3.000
  vertex -6.400 0.300 11.000
  vertex -6.400 -0.300 11.000
 endloop
endfacet
facet normal 0.0000 1.0000 0.0000
 outer loop
  vertex -6.400 0.300 3.000
  vertex -7.000 0.300 3.000
  vertex -7.000 0.300 11.000
 endloop
endfacet
facet normal 0.0000 1.0000 -0.0000
 outer loop
  vertex -6.400 0.300 3.000
  vertex -7.000 0.300 11.000
  vertex -6.400 0.300 11.000
 endloop
endfacet
facet normal -1.0000 0.0000 0.0000
 outer loop
  vertex -7.000 0.300 3.000
  vertex -7.000 -0.300 3.000
  vertex -7.000 -0.300 11.000
 endloop
endfacet
facet normal -1.0000 0.0000 0.0000
 outer loop
  vertex -7.000 0.300 3.000
  vertex -7.000 -0.300 11.000
  vertex -7.000 0.300 11.000
 endloop
endfacet
facet normal 0.0000 -1.0000 0.0000
 outer loop
  vertex 0.600 0.000 16.000
  vertex 0.600 0.000 4.500
  vertex 8.000 0.000 4.500
 endloop
endfacet
facet normal 0.0000 1.0000 0.0000
 outer loop
  vertex 0.600 0.150 16.000
  vertex 8.000 0.150 4.500
  vertex 0.600 0.150 4.500
 endloop
endfacet
facet normal 0.0000 -1.0000 0.0000
 outer loop
  vertex -6.200 0.000 10.500
  vertex -6.200 0.000 4.500
  vertex -1.000 0.000 4.500
 endloop
endfacet
facet normal 0.0000 1.0000 0.0000
 outer loop
  vertex -6.200 0.150 10.500
  vertex -1.000 0.150 4.500
  vertex -6.200 0.150 4.500
 endloop
endfacet
facet normal 0.0000 -1.0000 0.0000
 outer loop
  vertex 0.000 0.000 17.000
  vertex 0.000 0.000 15.600
  vertex 2.400 0.000 16.300
 endloop
endfacet
facet normal 0.0000 1.0000 0.0000
 outer loop
  vertex 0.000 0.000 17.000
  vertex 2.400 0.000 16.300
  vertex 0.000 0.000 15.600
 endloop
endfacet
endsolid boat
```

<details>
<summary>🍾 <b>A message in a bottle washed ashore…</b> <sub>(click to open)</sub></summary>

<br>

> *To whoever finds this:*
>
> This whole page is just Markdown, plus SVG images that carry their own animations.
> No JavaScript allowed, so every bit of motion lives inside the pictures.
>
> Press <kbd>Ctrl</kbd> + <kbd>F</kbd> and search for "treasure"; it's been here all along.
>
> — *the captain*

</details>

<div align="center">
<img src="assets/divider.svg" width="100%" alt="">
<sub>fair winds &amp; following seas</sub>
</div>
