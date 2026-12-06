# Global Urban Observatory — educational edition

Concept, analysis and development: **Rizah Murseli · 2026**.

The public map processes analyses on the visitor’s own computer, in the browser. The main classification engine uses a Web Worker. It does not send analysis jobs to Render. Satellite data, base maps and other external sources still require internet access.

Original code, analytical implementations, text and design in this edition may be used, studied, copied, adapted and redistributed for **noncommercial education and research**, with attribution and preservation of the license. Changes must be identified. Commercial use requires separate written permission. See LICENSE-EDUCATIONAL.txt and the map’s rights page. Third-party works retain their own licenses. This is a noncommercial source-available edition, not an unrestricted MIT release.

Readable application source is available at [source/app.js](https://rizahmurseli.github.io/urban-observatory-map/source/app.js). The repository contains the publishing workflow; GitHub Actions synchronizes the checksummed educational build every six hours and publishes it to Pages. It needs no access credential for the original development repository.

[Open the map](https://rizahmurseli.github.io/urban-observatory-map/)

## Compare cities

[Open the comparison](https://rizahmurseli.github.io/urban-observatory-map/compare.html). Select up to 12 settlements within one country or across countries. Presets cover Kosovo, the Balkans plus Istanbul, and a selection of world capitals. Maps use a common 10, 25, 50 or 75 km square extent and synchronized years. Evolution and Tracker are separate products. Colors distinguish decades for Evolution and individual years for Tracker. Areas are sampled estimates inside the box, not complete municipal totals.

Exports include PNG, full-series CSV and 30-second Full HD video (MP4 where supported, otherwise WebM), with legend and authorship. Analyses and video rendering run on the visitor’s device. Original code retains the noncommercial education/research license.

The main map’s guides and radial explanation are collapsed initially. Comparison focus mode hides setup controls; day and night appearances share the same data palette.

The comparison also offers an exploratory joined 1985–2026 Evolution + Tracker series. It retains Evolution detections through 2015 and adds newly detected Tracker pixels from 2017 onward. The Tracker 2016 baseline is excluded as an annual observation; different methods and native resolutions prevent treating the joined series as homogeneous. This option is included in PNG, CSV and video exports.

Official-language localization includes prebuilt Vietnamese and expanded labels for statistics, guides and dynamic narratives. Base UI conversion finishes before DOM localization, avoiding mixed Albanian/native labels. Shipped dictionary updates override stale cached translations; source acronyms and license identifiers stay unchanged.
