# File format capability matrix

Values describe what is possible **when the listed tools are installed**. Smoke tests cover only DOCX, XLSX, PPTX, PDF, JSON and ZIP round trips. All listed tools can run locally; an online service is optional and needs permission. 'Edit' means real modification, not text extraction.

## Documents

| Formats | Read | Create | Edit | Convert | Validate or repair check | Tools | Limits |
|---|---|---|---|---|---|---|---|
| DOCX, ODT, RTF | yes | yes | yes | yes | reopen and render | pandoc, python-docx, LibreOffice | Complex layout and tracked changes may be lost |
| DOC | yes | via convert | via convert | yes | render | LibreOffice | Legacy binary |
| PDF | yes | yes | limited | yes | parse and render | pypdf, pdfplumber, reportlab, tesseract | No reflow editing |
| TXT, Markdown, RST, AsciiDoc, HTML, XHTML, LaTeX, Typst | yes | yes | yes | yes | parser or build | text tools, pandoc, TeX, typst | Conversion can drop markup |
| EPUB | yes | yes | yes | yes | epubcheck | pandoc, zip tools | No DRM removal |
| MOBI, AZW | limited | limited | no | limited | open result | Calibre | Proprietary; DRM excluded |

## Spreadsheets and data

| Formats | Read | Create | Edit | Convert | Validate or repair check | Tools | Limits |
|---|---|---|---|---|---|---|---|
| XLSX, XLSM | yes | yes (XLSM: keep existing macros) | yes | yes | reopen and recalculate | openpyxl, pandas, LibreOffice | openpyxl does not calculate formulas |
| XLS, XLSB | yes | via convert | via convert | yes | compare values | LibreOffice, xlrd, pyxlsb | Macros and formatting at risk |
| ODS, CSV, TSV | yes | yes | yes | yes | schema check | pandas, LibreOffice | CSV has no types |
| Parquet, ORC, Arrow, Avro | yes | yes | rewrite | yes | schema check | pyarrow, fastavro | Columnar files are rewritten, not edited in place |
| JSON, JSONL, NDJSON, XML, YAML, TOML | yes | yes | yes | yes | parser and schema | standard parsers | YAML comments may be lost |
| SQLite, SQL dumps | yes | yes | yes | yes | integrity check | sqlite3, database tools | Back up first |

## Presentations

| Formats | Read | Create | Edit | Convert | Validate or repair check | Tools | Limits |
|---|---|---|---|---|---|---|---|
| PPTX | yes | yes | yes | yes | render | python-pptx, pptxgenjs | Animations poorly supported |
| PPT, ODP | yes | via convert | via convert | yes | render | LibreOffice | Fidelity varies |
| Keynote, Google Slides | export only | no | no | limited | review export | the native app | Work on PPTX or PDF exports |

## Images and graphics

| Formats | Read | Create | Edit | Convert | Validate or repair check | Tools | Limits |
|---|---|---|---|---|---|---|---|
| PNG, JPEG, JPG, WebP, TIFF, BMP, ICO, GIF | yes | yes | yes | yes | decode and view | Pillow, ImageMagick | Lossy re-save lowers quality |
| SVG | yes | yes | yes | yes | render | text editor, Inkscape | Scripts inside SVG are untrusted |
| HEIC, HEIF, AVIF | with plugin | with plugin | via convert | yes | decode | libheif, libavif | Codec support varies |
| RAW camera formats | yes | no | no | to raster | view | rawpy, darktable | Originals are read only |
| PSD, AI, EPS | limited | limited | limited | yes | render | psd-tools, Ghostscript, Inkscape | Layers and effects may be lost; native app advised |

## Audio

| Formats | Read | Create | Edit | Convert | Validate or repair check | Tools | Limits |
|---|---|---|---|---|---|---|---|
| WAV, MP3, FLAC, AAC, M4A, OGG, Opus, AIFF | yes | yes | yes | yes | ffprobe | FFmpeg | Generating speech needs a separate engine |
| WMA | yes | limited | via convert | yes | ffprobe | FFmpeg | Encoder support varies |
| MIDI | yes | yes | yes | render audio | parse | mido, FluidSynth | Audio depends on sound font |

## Video

| Formats | Read | Create | Edit | Convert | Validate or repair check | Tools | Limits |
|---|---|---|---|---|---|---|---|
| MP4, MKV, MOV, WebM, AVI, MPEG, M4V, 3GP, FLV, WMV | yes | yes | yes | yes | ffprobe and frame check | FFmpeg | Codecs and licensing vary |

## Subtitles

| Formats | Read | Create | Edit | Convert | Validate or repair check | Tools | Limits |
|---|---|---|---|---|---|---|---|
| SRT, VTT, ASS, SSA, TTML | yes | yes | yes | yes | timing check | text tools, FFmpeg | Styling lost between formats |

## Archives and packages

| Formats | Read | Create | Edit | Convert | Validate or repair check | Tools | Limits |
|---|---|---|---|---|---|---|---|
| ZIP, TAR, GZ, TGZ, BZ2, XZ, 7Z, ZST | yes | yes | repack | yes | list and test | zipfile, tarfile, 7z, zstd | Guard path traversal and size bombs |
| RAR | with tool | no | no | extract only | test | unrar | Creation needs licensed software |
| JAR, WAR, AAR | yes | via build | via build | limited | build and test | JDK, Gradle | Rebuild from source |
| APK, AAB, IPA, DEB, RPM, AppImage | inspect | via build | no | no | signature check | platform SDKs, packaging tools | Do not patch or re-sign software you do not own |

## Code and technical

| Formats | Read | Create | Edit | Convert | Validate or repair check | Tools | Limits |
|---|---|---|---|---|---|---|---|
| Source, config, notebooks, logs, API specs, schemas, project files | yes | yes | yes | yes | compile, lint, schema | language tools, nbformat | Never run untrusted code |
| Binary metadata and build artifacts | inspect | via build | no | no | checksum | file, exiftool | Read only |

## 3D, CAD, scientific

| Formats | Read | Create | Edit | Convert | Validate or repair check | Tools | Limits |
|---|---|---|---|---|---|---|---|
| OBJ, STL, PLY, GLTF, GLB | yes | yes | yes | yes | geometry check | trimesh, Blender | Materials may be lost |
| FBX | limited | via Blender | via Blender | yes | open in target | Blender | Proprietary |
| STEP, STP, IGES, DXF | yes | with CAD kernel | limited | limited | units and geometry | FreeCAD, CadQuery, ezdxf | Not certified engineering |
| DWG | limited | no | no | with external tool | compare | vendor or ODA tools | Proprietary; check license |
| VTK, DICOM, HDF5, NetCDF, FITS | yes | yes | limited | limited | library validator | vtk, pydicom, h5py, netCDF4, astropy | DICOM may hold patient data; keep local |

Repair: work on a copy; damaged files may be only partly recoverable.
