# ZedMonoTerm Nerd Font Mono

Terminal build of historical Zed Mono. Family: **ZedMonoTerm Nerd Font Mono**.

- Iosevka pinned to **v16.6.0**. All 24 original design variants are supported in its params/variants.toml; no-cv-ss and term spacing are supported in doc/custom-build.md.
- Source: https://github.com/zed-industries/zed-fonts/blob/main/zed-iosevka/private-build-plans.toml
- Preserves ss08 and original design variants. Sets family to Zed Mono Term and spacing to term.
- Four hinted TTFs: Regular, Bold, Italic, Bold Italic, normal 500-unit width.
- Official Nerd Fonts **v3.4.0** patcher: --complete --mono --careful.
- Validates ASCII, box-drawing and encoded PUA icon advances, family naming and fixed-pitch metadata.
- Main pushes/manual dispatch upload a ZIP under Actions. Push a v* tag to publish a GitHub Release.
- Font and embedded icon licenses included in archive.

## Plain terminal fonts (without Nerd Fonts)

Download the **ZedMonoTerm** artifact from a successful Build fonts run. It contains the four original hinted TTFs, copied directly from Iosevka before the patcher runs. Install and select **Zed Mono Term**. ASCII and box-drawing cell widths and family names are verified. The ZIP includes the OFL license and SHA256SUMS. Tagged releases include both the plain and Nerd Font archives.
