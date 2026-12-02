<!-- English version for submission to SRL; keep in sync with manuscrito_SRL_es.md (Spanish working version).
     Draft 1 Dec 2026. [VERIFY] = item to confirm before submission. -->
# From Fault to Façade: Multi-frequency SAR (C-, L- and X-band) and High-resolution Optical Observations of the 24 June 2026 Venezuela Earthquake Doublet along the La Guaira Coast

**Authors:** Jesús Enrique Flores-Riera¹* (ORCID: https://orcid.org/0000-0002-8167-4212) and Ivan Lizarazo¹ (ORCID: https://orcid.org/0000-0002-9954-6921) · ¹ Departamento de Agronomía, Facultad de Ciencias Agrarias, Universidad Nacional de Colombia, Bogotá, Colombia · * Corresponding author: [e-mail]; Facultad de Ciencias Agrarias, Universidad Nacional de Colombia, Carrera 30 No. 45-03, Bogotá D.C., Colombia

**Declaration of Competing Interests:** The authors declare no competing interests.

## Abstract
The 24 June 2026 strike-slip earthquake doublet (Mw 7.2 and 7.5) on the central coast of Venezuela was observed by synthetic aperture radar (SAR) at three wavelengths and by sub-meter optical imagery, which allows us to compare what each band sees from the fault to individual buildings. We processed and harmonized coseismic interferograms from Sentinel-1 (C-band) and NISAR (L-band), estimated coherence loss using pre-earthquake pairs, and co-registered Umbra spotlight images (X-band) with optical imagery at 0.35 m. Ascending Sentinel-1 and descending NISAR agree almost line by line along a coastal profile, although the vertical component is poorly resolved (R² = 0.21). Over forest, L-band retains usable coherence in 60% of pixels compared with 28% in C-band. Using about 55,000 reference buildings, coherence loss separates collapse better in L-band (area under the receiver operating characteristic curve, AUC = 0.63–0.66) than in C-band (0.57–0.60). In X-band, the local coefficient of variation and the shadow fraction separate destroyed buildings with AUC of 0.67–0.70, but only after correcting a 100–250 m image offset; without co-registration the result reverses. Within the coastal strip, neither distance to the fault nor the displacement gradient predicts damage (AUC = 0.47–0.53 under spatial cross-validation). These results indicate that deformation measured by interferometry is not sufficient to locate building-scale damage, and suggest combining L-band coherence over wide areas with co-registered X-band radar over critical sectors during rapid response.

## Introduction
Shallow strike-slip earthquakes that rupture near coastal urban areas combine two problems that remote sensing usually addresses separately: measuring ground deformation along the fault and locating damage in buildings. Interferometric synthetic aperture radar (InSAR) solves the first with millimeter precision over hundreds of kilometers (Rosen et al., 2000) and, through the loss of coherence between image pairs, also provides a first approximation to the second (Fielding et al., 2005; Yun et al., 2015). The quantitative validation of such damage maps remains an open question (O'Donnell et al., 2025), and recent sequences such as the 2023 Kahramanmaraş doublet have shown the value of combining several acquisition geometries to separate successive events (Tong et al., 2023).

Wavelength controls what each sensor can see. C-band, with short revisit times, loses coherence quickly over vegetation, whereas L-band penetrates the canopy and preserves the signal over forested and steep terrain (Zebker and Villasenor, 1992; Seppi et al., 2022; Villarroya-Carpio et al., 2022), at the cost of a greater sensitivity to the ionosphere, which must be corrected (Gomba et al., 2016; Nagaoka et al., 2025). At the other end, very high-resolution X-band radar resolves individual buildings and allows collapse to be recognized even from a single post-event image (Brunner et al., 2010; Wang et al., 2022; Macchiarulo et al., 2024), although its geolocation and radiometry require care. Reviews of the topic agree that no single sensor covers all the scales of the problem (Dell'Acqua and Gamba, 2012; Plank, 2014; Ge et al., 2020; Rao et al., 2023).

The 24 June 2026 earthquake doublet on the central coast of Venezuela offers an uncommon opportunity to compare these scales for a single event. The earthquake was recorded in C-band by Sentinel-1, in L-band by NISAR and ALOS-2, and in X-band by Umbra spotlight images released as open data, together with sub-meter optical images acquired before and after the earthquake. Scripps Institution of Oceanography/UC San Diego published rapid line-of-sight displacement maps (see Data and Resources), but we are not aware of an analysis that quantitatively compares the three bands from fault deformation to the damage of each building.

In this work we address three questions: (1) how much C- and L-band differ in measuring coseismic displacement, and why; (2) which band and which observable best detect urban damage; and (3) whether building-scale damage is related to InSAR-measured deformation or to distance to the fault. We first describe the data and the harmonization of the processing, then present the comparison between bands, damage detection, and the relationship between damage and deformation, and finally discuss what each band contributes to the rapid response to earthquakes.

## Data

### The Event
On 24 June 2026 a strike-slip earthquake doublet struck the central coast of Venezuela: an Mw 7.2 earthquake at 22:04:31 UTC with its epicenter at 10.371° N, 68.556° W, followed 33 s later by an Mw 7.5 at 22:05:04 UTC at 10.596° N, 67.221° W, both at 10 km depth according to the U.S. Geological Survey (USGS; see Data and Resources). The second event was located offshore La Guaira state, next to the offshore trace of the San Sebastián fault (Fig. 1), and the most severe damage was concentrated between Catia La Mar and Caraballeda.

### Synthetic Aperture Radar
We used three radar wavelengths (Table 1; Fig. 2). In C-band (λ = 5.55 cm), we used two coseismic Sentinel-1 pairs with a 7-day separation (18–25 June), one ascending (track 033) and one descending (track 025), processed with the Alaska Satellite Facility HyP3 service (INSAR_GAMMA; Hogenson et al., 2020) at 40 m. In L-band (λ = 23.8 cm), we used the NISAR geocoded unwrapped interferogram products (GUNW) of four coseismic tracks: 162A (13–25 June), 061A (18–30 June), 054D (17–29 June), and 126D (22 June–4 July), with a 12-day separation and between 1 and 10 days after the earthquake. To measure coherence loss we also used pre-earthquake pairs with the same geometry: Sentinel-1 6–18 and 13–18 June, and NISAR 162A (1–13 June), 061A (6–18 June), and 126D (10–22 June). As an external L-band reference, the supplement includes the ALOS-2 and NISAR displacements processed by Scripps Institution of Oceanography/UC San Diego (UCSD; see Data and Resources), which have not been peer reviewed and, in the case of ALOS-2, have no ionospheric correction.

In X-band (λ = 3.1 cm) we used Umbra spotlight images from the open data program (26 acquisitions between 26 June and 2 July, all after the earthquake). For the building-level analysis we selected the two scenes that cover the coast between Catia La Mar and Caraballeda with complementary geometries: 30 June 16:11 UTC (descending orbit, left-looking, 48.4° incidence, 29° squint) and 2 July 03:52 UTC (ascending, right-looking, 26.8° incidence, 10° squint). We used the GEC product (geocoded to the ellipsoid, 8-bit amplitude, 0.31 m pixel); the open catalog contains no Umbra pair with repeat geometry, so X-band does not allow interferometry for this event.

### Optical Imagery and Reference Damage
To interpret damage we used two open-access Vantor optical images: 21 March 2026 (before the earthquake; 0.42 m; 3% cloud cover) and 29 June 2026 (after; 0.48 m) (see Data and Resources). The building-level reference damage combines the classification of the Humanitarian OpenStreetMap Team (HOTOSM) and the Copernicus Emergency Management Service (activation EMSR884) into three classes: destroyed, damaged, and undamaged. The layer contains 55,069 buildings in the study area (484 destroyed, 8114 damaged, and 46,471 undamaged); the coastal strip used to relate damage to deformation contains 46,136 (415 destroyed, 5749 damaged, and 39,972 undamaged). This reference is partly automatic and contains label noise, which we treat as a limitation.

## Methods

### Harmonization of the Interferometry
We expressed all line-of-sight (LOS) displacements in millimeters, positive toward the satellite, and resampled them onto a common 0.0008° grid (≈ 88 m). We masked pixels with coherence below 0.3 and excluded the sea, so coverage is reported over land. Each product was referenced to its far field by subtracting the median LOS of the pixels more than 20 km from the active faults of the GEM database (Styron and Pagani, 2020), which for Venezuela compiles the mapping of Audemard et al. (2000). For NISAR we subtracted the ionospheric screen estimated by the split-spectrum method (Gomba et al., 2016) included in the GUNW. Table 2 summarizes the reference offset, ionospheric correction and coherence of each product. Phase unwrapping was performed by the data provider on the full scene; our subsets are later.

When comparing our NISAR products with those of UCSD for the same pair and track, we found a ≈ 8-km-wide strip along the eastern edge of track 162A (frame 7) with incorrectly unwrapped phase: there, the difference with UCSD is −43 to −77 mm, compared with ≈ 0 mm more than 10 km from the edge. We masked 10 km of that edge (a geometric criterion, independent of UCSD). After this correction, the seam between tracks 162A and 061A decreased from 148 to 28 mm (root-mean-square [RMS] of the difference in the overlap), and the agreement with UCSD is R² = 0.89–0.99 and root-mean-square error (RMSE) = 17.5–42 mm depending on the track (Table S3).

We merged products of the same sensor family and the same orbit direction into mosaics, equalizing the offset with the median of the difference in the overlap; we never mixed sensors or directions. A mosaic is used in the figures only if the dispersion of its seam (median absolute deviation, MAD) is ≤ 40 mm; otherwise, the individual product with the largest land coverage is shown (the case of descending NISAR). Metrics were always computed on individual products.

### East–Up Decomposition
With an ascending and a descending product in the same pixel, we solved for the East and Up components in each band by least squares (Wright et al., 2004), assuming zero North displacement, as UCSD did; the near-polar orbit geometry is barely sensitive to the North component. We compared L-band with C-band only on land pixels where both have a solution.

### Coherence by Land Cover
To relate coherence to the terrain, we resampled the 10 m ESA WorldCover 2021 classification (Zanaga et al., 2022) to the common grid (mode) and computed, by class and by band, the full coseismic coherence, without the 0.3 mask, of the two Sentinel-1 and four NISAR products. We compared the bands with Cliff's δ (Cliff, 1993) and the classes with the Kruskal–Wallis test (Kruskal and Wallis, 1952).

### Damage from Coherence Loss (C- and L-band)
Following damage maps based on coherence loss (Fielding et al., 2005; Yun et al., 2015), for each track we estimated ΔCOH = coh_pre − coh_co between the pre-earthquake pair and the coseismic pair of the same geometry, and sampled it at each reference building. We tested whether ΔCOH separates the damage classes with the Kruskal–Wallis test and measured the effect size between destroyed and undamaged buildings with Cliff's δ, with 95% confidence intervals from bootstrap resampling (Efron, 1979), and with the area under the receiver operating characteristic curve (AUC = (δ + 1)/2).

### X-band Damage: Co-registration and Building-level Indices
The Umbra GEC product is geocoded to the ellipsoid without terrain correction, and along this coast it appears shifted by 100–250 m relative to the optical images. We measured this offset manually in five windows, four urban windows of 700 m (S1–S4) and one of 1100 m over Maiquetía airport (S5), by dragging the radar image over the edges of the post-event optical image in 0.35 m subsets. We stored one constant offset per window and scene; as a check we also computed the normalized mutual information between both images (Studholme et al., 1999). The offsets are systematic for each scene: +151 to +195 m east and −75 to −86 m north for the 48° scene, and −40 to +35 m east and +90 to +120 m north for the 27° scene. The residual co-registration error, measured as the remaining offset in four quadrants by edge correlation, is ≈ 5 m on flat terrain (airport) and 20–29 m on urban slopes (Table S6); tall buildings do not match completely because of layover.

For each building, buffered by 10 m around its footprint, we computed on the intensity filtered with a ≈ 2.5 m Lee filter (Lee, 1980): the mean and 90th-percentile backscatter (relative dB, because the open GEC is 8-bit and not calibrated), the local coefficient of variation (CV), the fractions of bright (> 95th percentile of the window) and shadow (< 10th percentile) pixels, and four texture measures from the gray-level co-occurrence matrix (GLCM; Haralick et al., 1973). We compared the classes with the Kruskal–Wallis test, with the ε² effect size (Tomczak and Tomczak, 2014) and the Holm (1979) correction for multiple comparisons among indices, and with Cliff's δ (95% confidence interval from 2000 bootstrap resamples). As a sensitivity analysis we repeated everything without applying the offset.

### Damage versus Deformation and Distance to the Fault
For each building we computed the distance to the nearest active fault and the magnitude of the horizontal LOS gradient, |∇LOS| = [(∂LOS/∂x)² + (∂LOS/∂y)²]^½, in mm/km, as an indicator of ground deformation. The gradient was computed for each track after a gap-aware Gaussian smoothing (σ = 1.5 pixels) and combined among tracks of the same band with the median (two in C-band, four in L-band); the gradient does not depend on the constant offset between products. We fitted logistic regressions of damage as a function of the logarithm of distance and of the standardized gradients, and evaluated their predictive skill with the AUC obtained by spatial cross-validation (Roberts et al., 2017): 2 km × 2 km blocks distributed into five groups, so that spatial autocorrelation does not inflate the AUC.

## Results

### C- and L-band Displacement
Both bands record the coseismic displacement field along the entire coast (Figs. 3 and 4). In a north–south profile at 66.95° W (Fig. 6), ascending Sentinel-1 and descending NISAR, which look toward the same side in the east–west direction, agree almost line by line between 10.40° and 10.53° N, which constitutes an independent cross-validation between bands. The opposite signs between NISAR and Sentinel-1 (or ALOS-2) in the same orbit direction are explained because NISAR is left-looking (Fig. 2c). The L-band East component reproduces the C-band one (R² = 0.57; L − C bias = −104 mm; RMSE = 165 mm), but the Up component is poorly resolved (R² = 0.21; RMSE = 45 mm) on the 10.8% of land pixels where both bands have a solution (Fig. 5; Table S3). This agrees with UCSD, which also does not resolve East and Up with C-band.

### Coherence by Land Cover
L-band retains much more coherence over vegetation (Fig. 7). Over forest, 60% of L-band pixels exceed a coherence of 0.3, compared with 28% in C-band (Cliff's δ L − C = +0.39); over shrubland, 95% compared with 71% (δ = +0.43). Over urban areas and bare ground C-band is more coherent (δ = −0.40 and −0.37), which we attribute to its shorter temporal separation (7 versus 12 days). This contrast is the one expected from temporal and volume decorrelation, which affects short wavelengths more over vegetation (Zebker and Villasenor, 1992). Differences among classes are significant in both bands (Kruskal–Wallis, p < 0.001).

### Damage from Coherence Loss
Coherence loss is larger for destroyed buildings in all tracks (Fig. 8; Table 3). L-band separates collapse better: Cliff's δ of destroyed versus undamaged = 0.26–0.32 (AUC = 0.63–0.66), compared with 0.15–0.19 (AUC = 0.57–0.60) in C-band. Neither band separates damaged from intact buildings well (|δ| ≤ 0.05).

### Building-scale Damage in X-band
The five co-registered windows contain 1429 reference buildings (68 destroyed, 266 damaged, and 1095 undamaged). The direct comparison with the optical images shows that the collapses visible as debris in the post-event image coincide, once the scene is co-registered, with areas of more uniform texture in the radar image (Fig. 9a; all windows in Figs. S8 and S9). Destroyed buildings appear more homogeneous and with less shadow than intact ones (Fig. 9b; Table 3; the eight indices in Fig. S10 and Table S5), consistent with the loss of the double bounces and shadow produced by standing façades (Brunner et al., 2010). In the 27° scene, the local CV has δ = −0.40 (95% confidence interval: −0.51 to −0.29; AUC = 0.70) and the shadow fraction δ = −0.34 (−0.47 to −0.20; AUC = 0.67), both with Holm-corrected p < 0.001. The 48° scene shows the same, weaker pattern: shadow fraction δ = −0.22 (−0.36 to −0.06). Without co-registration the result reverses or disappears: the local CV of the 27° scene changes from −0.40 to +0.18, and the shadow fraction from −0.34 to +0.33 (Table S7).

### Damage Detection by Band
Combining the three bands (Table 3), the ability to separate destroyed buildings increases with resolution and suitable wavelength: C-band 0.57–0.60, L-band 0.63–0.66, and X-band 0.67–0.70 (separation AUC).

### Damage versus Deformation and Distance to the Fault
Within the coastal strip, neither distance to the fault nor the deformation gradient explains which buildings were damaged (Fig. 10). The proportion of damaged buildings reaches 15%–16% between 1 and 2 km from the fault, compared with ≈ 9% within 1 km, and the proportion of destroyed buildings does not exceed 1.5% in any interval. Under spatial cross-validation, the AUC is 0.47–0.53 for all models (distance, C-band gradient, L-band gradient, and their combinations), that is, equivalent to chance. The damaged proportion even decreases where the gradient is largest, which we interpret as a sampling bias: pixels in the most damaged areas decorrelate and fall outside the coherence mask.

## Discussion
C- and L-band describe the same coseismic displacement field along the coast, and the almost exact agreement between ascending Sentinel-1 and descending NISAR in the profile of Figure 6 is an independent validation, because both sensors differ in wavelength, orbit, and look side. Differences appear when the motion is decomposed: the East component is consistent between bands, but the Up component is poorly resolved with the available geometries and common coverage, a result that agrees with UCSD. Part of the remaining differences may arise because the time windows include between 1 and 10 days after the earthquake, so that a fraction of the L-band signal could be early postseismic.

Coherence explains much of what each band can measure. Over vegetation, L-band retains usable coherence in twice as many pixels as C-band, as expected from its greater penetration (Seppi et al., 2022), whereas over urban areas and bare ground C-band, with a shorter temporal separation, is more coherent. This complementarity has a practical consequence: L-band is preferable for the displacement field on the forested slopes of the Coastal Cordillera, and C-band for detail in urban centers when the revisit time is short.

For damage, coherence loss separates collapse better in L-band than in C-band, but neither distinguishes damaged from intact buildings. At the building scale, X-band provides the best separation with simple single-date indices: destroyed buildings lose the shadow and variability produced by standing façades, consistent with studies that use very high-resolution radar and machine learning for the same purpose (Macchiarulo et al., 2024). The progression of the separation AUC from C- to L- to X-band summarizes the argument of this article: what is sufficient to measure the fault is not sufficient to see the façade.

The X-band co-registration proved critical. The Umbra GEC was shifted by 100–250 m relative to the optical image, and without correcting this offset the building-level indices reverse their sign. Geolocation accuracy is a known limitation even for C- and L-band sensors (Yunjun et al., 2022), and in very high-resolution products without terrain correction the error exceeds the size of the buildings. We therefore recommend always reporting the applied offset together with a sensitivity analysis such as the one presented here.

The lack of a relationship between damage and deformation (Fig. 10) must be interpreted with care. Within the coastal strip, less than about 8 km from the fault, neither the distance nor the LOS displacement gradient predicts which buildings were damaged when the model is evaluated with spatial cross-validation. This is consistent with damage responding mainly to shaking, site effects, and the vulnerability of each structure, rather than to static deformation of tens of millimeters per kilometer. In addition, the range of distances is short and the most damaged areas lose coherence and fall outside the gradient computation, so the result does not rule out a relationship at the regional scale.

This analysis has limitations. The UCSD products have not been peer reviewed and those from ALOS-2 lack ionospheric correction; the NISAR products are provisional; the Up component is poorly resolved; the open Umbra GEC is not radiometrically calibrated and has no pre-event image with the same geometry; and the reference damage is partly automatic, with label noise. Even so, combining L-band coherence to cover wide areas with X-band radar targeted at critical sectors, always with verified co-registration, offers a practical path for rapid damage assessment after future earthquakes in the region.

## Conclusions
C- and L-band consistently record the coseismic displacement of the 2026 doublet along the La Guaira coast, and their agreement along the coastal profile constitutes an independent cross-validation; the Up component, however, is not well resolved with the available data. L-band retains coherence over vegetation where C-band loses it, and separates collapse better through coherence loss. X-band, with simple single-date indices, provides the best separation at the building scale, provided that the image is co-registered. Finally, InSAR-measured deformation does not predict building-by-building damage, which underscores the need for damage-specific observables to go from the fault to the façade.

## Data and Resources
- Epicenters and magnitudes: USGS Earthquake Hazards Program, events us6000t7zc and us6000t7zp, https://earthquake.usgs.gov (last accessed December 2026).
- Sentinel-1 data (Copernicus, European Space Agency) processed with the Alaska Satellite Facility (ASF) HyP3 service, https://hyp3-docs.asf.alaska.edu; NISAR GUNW products from NASA/ISRO distributed by the ASF DAAC, https://search.asf.alaska.edu (last accessed December 2026).
- Umbra Open Data Program, CC BY 4.0, https://umbra.space/open-data (last accessed December 2026).
- Optical imagery © 2026 Vantor (formerly Maxar), Vantor Open Data Program, released for the earthquake emergency under the Creative Commons Attribution-NonCommercial 4.0 license (CC BY-NC 4.0; https://vantor-opendata.s3.amazonaws.com/LICENSE.TXT): scenes B160001100FF4510 (21 March 2026) and B140001100B5CA10 (29 June 2026), https://vantor-opendata.s3.amazonaws.com/events/Venezuela-Earthquake-Jun-2026/ (last accessed December 2026).
- Reference damage: Humanitarian OpenStreetMap Team, https://www.hotosm.org, and Copernicus Emergency Management Service, activation EMSR884, https://emergency.copernicus.eu (last accessed December 2026).
- UCSD/Scripps displacements (not peer reviewed): R. Garcia Gonzalez, M. Zebker, M. Brandin, B. Wu, Y. Magen, E. Tymofyeyeva, and D. Sandwell, "M7.5 Venezuela Earthquake: Line of sight displacement revealed by NISAR, ALOS-2 and Sentinel-1 Interferometry," https://topex.ucsd.edu/VNZ_7.5/index.html (last updated 14 August 2026; last accessed December 2026).
- Active faults: GEM Global Active Faults Database, https://github.com/GEMScienceTools/gem-global-active-faults; land cover: ESA WorldCover 2021 v200, https://esa-worldcover.org (last accessed December 2026).
- Color-vision-deficiency-friendly scientific color maps of Crameri (2018) (Crameri et al., 2020).
- Use of artificial intelligence: the authors used Claude (Anthropic models, including Claude Opus 5.5) through the Claude Code assistant to write and debug the Python processing code and the reproducible notebook, to draft and translate (Spanish–English) parts of the manuscript and supplement text, and to format the reference list. The figures were produced by the authors' code (Matplotlib), not by image-generation tools. The authors ran and verified all code, numbers and text, and take full responsibility for the content.
- Code and reproducible notebook: https://github.com/jf-floresriera/SAR_multifrequency (Zenodo DOI in the submitted version).

## Supplemental Material
The supplement (a separate file) includes the line-of-sight displacement of the seven UCSD products (ALOS-2 and NISAR) over the region and along the coast (Figs. S1 and S2); the fringes, displacement, and profile including the UCSD products (Figs. S3–S5); the NISAR mosaics after trimming the edge of track 162A (Fig. S6); the timeline of acquisitions and pairs used (Fig. S7); the five X-band windows without and with the damage classification (Figs. S8 and S9); the eight X-band indices per scene (Fig. S10); and tables of per-product quality (Table S1), mosaic seams (Table S2), comparisons between bands and with UCSD (Table S3), ΔCOH per track (Table S4), complete X-band indices (Table S5), co-registration quality (Table S6), sensitivity to co-registration (Table S7), fault distance and LOS gradients by damage class (Table S8), and logistic regressions (Table S9).

## Acknowledgments
We thank the Alaska Satellite Facility (HyP3 and ASF DAAC), NASA and ISRO (NISAR), the European Space Agency and the Copernicus Programme (Sentinel-1 and activation EMSR884), the Umbra Open Data Program, the Vantor Open Data Program, the Humanitarian OpenStreetMap Team, and the UCSD/Scripps InSAR group for making their data and products openly available during the emergency.
<!-- Add funding here, if any. -->

## References

Audemard, F. A., M. N. Machette, J. W. Cox, R. L. Dart, and K. M. Haller (2000). Map and database of Quaternary faults in Venezuela and its offshore regions, U.S. Geol. Surv. Open-File Rept. 00-018, doi: 10.3133/ofr0018.

Brunner, D., G. Lemoine, and L. Bruzzone (2010). Earthquake damage assessment of buildings using VHR optical and SAR imagery, IEEE Trans. Geosci. Remote Sens. 48, no. 5, 2403–2420, doi: 10.1109/TGRS.2009.2038274.

Cliff, N. (1993). Dominance statistics: Ordinal analyses to answer ordinal questions, Psychol. Bull. 114, no. 3, 494–509, doi: 10.1037/0033-2909.114.3.494.

Crameri, F. (2018). Scientific colour maps, Zenodo, doi: 10.5281/zenodo.1243862.

Crameri, F., G. E. Shephard, and P. J. Heron (2020). The misuse of colour in science communication, Nat. Commun. 11, 5444, doi: 10.1038/s41467-020-19160-7.

Dell'Acqua, F., and P. Gamba (2012). Remote sensing and earthquake damage assessment: Experiences, limits, and perspectives, Proc. IEEE 100, no. 10, 2876–2890, doi: 10.1109/JPROC.2012.2196404.

Efron, B. (1979). Bootstrap methods: Another look at the jackknife, Ann. Stat. 7, no. 1, 1–26, doi: 10.1214/aos/1176344552.

Fielding, E. J., M. Talebian, P. A. Rosen, H. Nazari, J. A. Jackson, M. Ghorashi, and R. Walker (2005). Surface ruptures and building damage of the 2003 Bam, Iran, earthquake mapped by satellite synthetic aperture radar interferometric correlation, J. Geophys. Res. 110, no. B3, B03302, doi: 10.1029/2004JB003299.

Ge, P., H. Gokon, and K. Meguro (2020). A review on synthetic aperture radar-based building damage assessment in disasters, Remote Sens. Environ. 240, 111693, doi: 10.1016/j.rse.2020.111693.

Gomba, G., A. Parizzi, F. De Zan, M. Eineder, and R. Bamler (2016). Toward operational compensation of ionospheric effects in SAR interferograms: The split-spectrum method, IEEE Trans. Geosci. Remote Sens. 54, no. 3, 1446–1461, doi: 10.1109/TGRS.2015.2481079.

Haralick, R. M., K. Shanmugam, and I. Dinstein (1973). Textural features for image classification, IEEE Trans. Syst. Man Cybern. SMC-3, no. 6, 610–621, doi: 10.1109/TSMC.1973.4309314.

Hogenson, K., H. Kristenson, J. Kennedy, A. Johnston, J. Rine, T. Logan, J. Zhu, F. Williams, J. Herrmann, J. Smale, and F. Meyer (2020). Hybrid Pluggable Processing Pipeline (HyP3): A cloud-native infrastructure for generic processing of SAR data, Zenodo, doi: 10.5281/zenodo.4646138.

Holm, S. (1979). A simple sequentially rejective multiple test procedure, Scand. J. Stat. 6, no. 2, 65–70.

Kruskal, W. H., and W. A. Wallis (1952). Use of ranks in one-criterion variance analysis, J. Am. Stat. Assoc. 47, no. 260, 583–621, doi: 10.1080/01621459.1952.10483441.

Lee, J.-S. (1980). Digital image enhancement and noise filtering by use of local statistics, IEEE Trans. Pattern Anal. Mach. Intell. PAMI-2, no. 2, 165–168, doi: 10.1109/TPAMI.1980.4766994.

Macchiarulo, V., G. Giardina, P. Milillo, Y. D. Aktas, and M. R. Z. Whitworth (2024). Integrating post-event very high resolution SAR imagery and machine learning for building-level earthquake damage assessment, Bull. Earthq. Eng. 23, no. 12, 5021–5047, doi: 10.1007/s10518-024-01877-1.

Nagaoka, S., Y. Takada, and Y. Morishita (2025). Improved application of the split-spectrum method to L-band interferograms for ionospheric phase mitigation: A practical recipe, Earth Planets Space 77, no. 1, 82, doi: 10.1186/s40623-025-02206-9.

O'Donnell, T. M., P. Zimmaro, E. J. Fielding, and J. P. Stewart (2025). Quantitative validation of NASA ARIA damage proxy maps for detection of ground displacement from surface fault rupture from the 2019 Ridgecrest earthquake sequence, Earthq. Spectra 41, no. 5, 3273–3298, doi: 10.1177/87552930251377727.

Plank, S. (2014). Rapid damage assessment by means of multi-temporal SAR—A comprehensive review and outlook to Sentinel-1, Remote Sens. 6, no. 6, 4870–4906, doi: 10.3390/rs6064870.

Rao, A., J. Jung, V. Silva, G. Molinario, and S.-H. Yun (2023). Earthquake building damage detection based on synthetic-aperture-radar imagery and machine learning, Nat. Hazards Earth Syst. Sci. 23, no. 2, 789–807, doi: 10.5194/nhess-23-789-2023.

Roberts, D. R., V. Bahn, S. Ciuti, M. S. Boyce, J. Elith, G. Guillera-Arroita, S. Hauenstein, J. J. Lahoz-Monfort, B. Schröder, W. Thuiller, D. I. Warton, B. A. Wintle, F. Hartig, and C. F. Dormann (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure, Ecography 40, no. 8, 913–929, doi: 10.1111/ecog.02881.

Rosen, P. A., S. Hensley, I. R. Joughin, F. K. Li, S. N. Madsen, E. Rodríguez, and R. M. Goldstein (2000). Synthetic aperture radar interferometry, Proc. IEEE 88, no. 3, 333–382, doi: 10.1109/5.838084.

Seppi, S. A., C. López-Martinez, and M. J. Joseau (2022). Assessment of L-band SAOCOM InSAR coherence and its comparison with C-band: A case study over managed forests in Argentina, Remote Sens. 14, no. 22, 5652, doi: 10.3390/rs14225652.

Studholme, C., D. L. G. Hill, and D. J. Hawkes (1999). An overlap invariant entropy measure of 3D medical image alignment, Pattern Recogn. 32, no. 1, 71–86, doi: 10.1016/S0031-3203(98)00091-0.

Styron, R., and M. Pagani (2020). The GEM Global Active Faults Database, Earthq. Spectra 36, no. 1_suppl, 160–180, doi: 10.1177/8755293020944182.

Tomczak, M., and E. Tomczak (2014). The need to report effect size estimates revisited: An overview of some recommended measures of effect size, Trends Sport Sci. 21, no. 1, 19–25.

Tong, X., Y. Wang, and S. Chen (2023). Coseismic deformation of the 2023 Türkiye earthquake doublet from Sentinel-1 InSAR and implications for earthquake hazard, Seismol. Res. Lett. 95, no. 2A, 574–583, doi: 10.1785/0220230282.

Villarroya-Carpio, A., J. M. Lopez-Sanchez, and M. E. Engdahl (2022). Sentinel-1 interferometric coherence as a vegetation index for agriculture, Remote Sens. Environ. 280, 113208, doi: 10.1016/j.rse.2022.113208.

Wang, C., Y. Zhang, T. Xie, L. Guo, S. Chen, J. Li, and F. Shi (2022). A detection method for collapsed buildings combining post-earthquake high-resolution optical and synthetic aperture radar images, Remote Sens. 14, no. 5, 1100, doi: 10.3390/rs14051100.

Wright, T. J., B. E. Parsons, and Z. Lu (2004). Toward mapping surface deformation in three dimensions using InSAR, Geophys. Res. Lett. 31, no. 1, L01607, doi: 10.1029/2003GL018827.

Yun, S.-H., K. Hudnut, S. Owen, F. Webb, M. Simons, P. Sacco, E. Gurrola, G. Manipon, C. Liang, E. Fielding, P. Milillo, H. Hua, and A. Coletta (2015). Rapid damage mapping for the 2015 Mw 7.8 Gorkha earthquake using synthetic aperture radar data from COSMO–SkyMed and ALOS-2 satellites, Seismol. Res. Lett. 86, no. 6, 1549–1556, doi: 10.1785/0220150152.

Yunjun, Z., H. Fattahi, X. Pi, P. Rosen, M. Simons, P. Agram, and Y. Aoki (2022). Range geolocation accuracy of C-/L-band SAR and its implications for operational stack coregistration, IEEE Trans. Geosci. Remote Sens. 60, 1–19, doi: 10.1109/TGRS.2022.3168509.

Zanaga, D., R. Van De Kerchove, D. Daems, W. De Keersmaecker, C. Brockmann, G. Kirches, J. Wevers, O. Cartus, M. Santoro, S. Fritz, M. Lesiv, M. Herold, N.-E. Tsendbazar, P. Xu, F. Ramoino, and O. Arino (2022). ESA WorldCover 10 m 2021 v200, Zenodo, doi: 10.5281/zenodo.7254221.

Zebker, H. A., and J. Villasenor (1992). Decorrelation in interferometric radar echoes, IEEE Trans. Geosci. Remote Sens. 30, no. 5, 950–959, doi: 10.1109/36.175330.

## Figure Captions
**Figure 1.** Location of the 24 June 2026 earthquake doublet. (a) Context in northern South America. (b) Central Venezuela with the active faults of the GEM database (Styron and Pagani, 2020) and the USGS epicenters (Mw 7.2 and 7.5). (c) La Guaira coast with damage sites and reference towns.
Alt-text: Map set showing that the Mw 7.5 epicenter lies offshore about 20 km west of Catia La Mar, next to the San Sebastián fault, while the Mw 7.2 epicenter lies inland about 70 km farther west. Along the La Guaira coast the San Sebastián fault runs just offshore and parallel to the shoreline, the Tacagua fault branches inland toward Caracas, and the damage sites extend about 30 km along a narrow coastal strip from Catia La Mar to Naiguatá.

**Figure 2.** Data used. (a) Location. (b) Footprints of Sentinel-1 (C-band), NISAR (L-band), ALOS-2 processed by UCSD (L-band), the Umbra spotlight scenes (X-band), and the Vantor optical images, with reference cities and epicenters. (c) Flight heading (solid arrow) and look direction (dashed arrow) of each sensor and geometry, with the incidence angle.
Alt-text: Footprint map and compass diagrams. Sentinel-1 and NISAR frames cover the whole region, ALOS-2 frames cover the inland area, optical footprints cluster between Puerto Cabello and Caracas, and the small Umbra scenes concentrate on the La Guaira coast, where all sensors overlap. Sentinel-1 and ALOS-2 look east on ascending and west on descending tracks, whereas NISAR looks the opposite way, so ascending Sentinel-1 and descending NISAR view the ground from the same side. Incidence angles range from 27 to 48 degrees.

**Figure 3.** Coseismic interferometric fringes in C-band (Sentinel-1) and L-band (NISAR) in ascending and descending geometries. Each color cycle corresponds to half a wavelength of line-of-sight displacement (28 mm in C-band and 119 mm in L-band). Cyclic color map romaO (Crameri, 2018).
Alt-text: Four wrapped-phase maps. Dense fringes concentrate south of the coast between about 67.1 and 66.8 degrees west, near the junction of the San Sebastián and Tacagua faults. The C-band interferograms are noisy and lose the fringes over much of the forested mountains, whereas the L-band interferograms show continuous broad fringe bands across the mountains, recording several hundred millimeters of displacement with far fewer cycles.

**Figure 4.** Coseismic line-of-sight (LOS) displacement (mm; positive toward the satellite) from Sentinel-1 and NISAR in ascending and descending geometries, on the same scale (±400 mm), with contours every 100 mm (solid positive, dashed negative). Reversed roma color map truncated to 5%–95%.
Alt-text: Four displacement maps. The C-band maps show moderate values with large gaps over vegetation. The L-band maps are nearly continuous: ascending NISAR shows motion away from the satellite of about 300 to 400 mm along the coast west of 67.0 degrees west, and descending NISAR shows motion toward the satellite above 300 mm near the coast that decreases inland. The opposite signs in the two geometries are expected for mainly horizontal motion.

**Figure 5.** East and Up components of displacement in C- and L-band, obtained by least squares from the ascending and descending geometries assuming zero North displacement, and L − C difference on common land pixels.
Alt-text: Six maps. The East component in L-band shows westward motion of up to about 400 mm along the coast west of 67.0 degrees west; in C-band it is smaller and patchier. The Up component is small and noisy in L-band, whereas C-band shows uplift above 100 mm in the hills south of La Guaira that L-band does not reproduce, so the L minus C difference is largest there. This illustrates the poorly resolved vertical component.

**Figure 6.** North–south profile of line-of-sight displacement at 66.95° W (median per latitude bin). Ascending Sentinel-1 and descending NISAR, which look toward the same side in the east–west direction, agree almost line by line between 10.40° and 10.53° N.
Alt-text: Line graph of median displacement versus latitude from 10.40 to 10.60 degrees north. Ascending Sentinel-1 and descending NISAR both increase northward from about 50 to 100 mm to about 300 mm near 10.53 degrees, with nearly overlapping curves; descending NISAR reaches about 570 mm at the coast. Descending Sentinel-1 and ascending NISAR are negative and decrease northward to about minus 350 and minus 700 mm. Gaps near 10.54 to 10.58 degrees are pixels below the coherence threshold.

**Figure 7.** Coseismic coherence by band and land cover (ESA WorldCover 2021). (a) Distribution of coherence in C-band (Sentinel-1, 7 days) and L-band (NISAR, 12 days) by class, with Cliff's δ L − C. (b) Percentage of pixels with coherence ≥ 0.3. The dotted line in (a) marks the 0.3 threshold.
Alt-text: Box plots and bar chart. In tree cover, L-band median coherence is about 0.34 versus 0.24 in C-band, and 60 percent of L-band pixels exceed 0.3 versus 28 percent in C-band; L-band is also higher in shrubland. In built-up and bare areas C-band coherence is higher (median about 0.80 versus 0.67 in built-up areas), although both bands keep more than 80 percent of pixels above the threshold.

**Figure 8.** Coherence loss (ΔCOH = pre-event coherence − coseismic coherence) in C- and L-band. Maps per track and distribution by damage class of the reference buildings, with Cliff's δ and the AUC of destroyed versus undamaged.
Alt-text: Five coherence-loss maps of the coast with paired box plots. Loss is highest along the urbanized coastal strip, where destroyed buildings cluster. The C-band maps are noisier, and destroyed, damaged and undamaged buildings have similar distributions (AUC 0.57 to 0.60). In L-band the background loss is lower and destroyed buildings show clearly higher loss than the other classes (AUC 0.63 to 0.66). Track 162A covers only the western half of the coast after edge trimming.

**Figure 9.** Building-scale damage in X-band. (a) Windows S2 and S1 (700 × 700 m) in the Vantor optical image before (21 March 2026) and after the earthquake (29 June 2026) and in the Umbra scenes at 48° (30 June) and 27° (2 July), co-registered with the offset measured in each window; outlines: destroyed buildings according to HOTOSM and Copernicus EMS. (b) Distribution by damage class of the two indices that best separate destroyed from undamaged buildings in each scene, with Cliff's δ (in parentheses, without co-registration), the ε² effect size, and the Holm-corrected p-value. Boxes: interquartile range and median; whiskers: 1.5 times the interquartile range. Optical imagery © 2026 Vantor, Open Data Program, CC BY-NC 4.0; Umbra Open Data, CC BY 4.0.
Alt-text: Top: two 700 m hillside windows near 67.01 degrees west. The post-event optical images show collapsed buildings as light rubble patches inside the outlines; in the co-registered radar images the outlines fall on areas of more uniform texture and less shadow than the surrounding intact blocks. Bottom: box plots show that destroyed buildings (68) have lower local coefficient of variation and shadow fraction than damaged (266) and undamaged (1095) buildings, most clearly in the 27 degree scene; in the 48 degree scene the local coefficient of variation is not significant.

**Figure 10.** Damage versus deformation and distance to the fault. (a) Horizontal gradient of L-band line-of-sight displacement (median of four tracks) with buildings by damage class, the San Sebastián fault (dashed line), and reference towns. (b) Percentage of damaged and destroyed buildings (mutually exclusive classes) by distance to the fault, with 95% Wilson confidence intervals. (c) Percentage of buildings with damage per gradient bin in C- and L-band. (d) Receiver operating characteristic curves of the logistic regressions with AUC from spatial cross-validation (2 km blocks).
Alt-text: Map and three graphs. The L-band displacement gradient is highest, above 300 mm per km, near Catia La Mar, while damaged and destroyed buildings are spread along the whole coast. The share of damaged buildings peaks at about 15 percent between 1 and 2 km from the fault and does not decrease steadily with distance; destroyed buildings stay below 2 percent. The share of damaged buildings falls from about 20 to 5 percent as the gradient increases. The ROC curves lie close to the diagonal (AUC 0.47 to 0.53), showing no predictive skill.
