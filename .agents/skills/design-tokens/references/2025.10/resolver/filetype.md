<!-- Design Tokens Resolver Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/#filetype . Read-only. -->

<a id="filetype"></a>

<a id="x3-filetype"></a>

## 3. Filetype

<a id="format"></a>

<a id="x3-1-format"></a>

### 3.1 Format

A resolver document *MUST* use standard JSON syntax (\[[RFC8259](appendix.md#bib-rfc8259)\]).

Tools *MAY* support extensions such as [JSONC](https://jsonc.org/) or [JSON5](https://json5.org/) so long as the document may be converted to normal JSON without affecting token values.

<a id="file-extension"></a>

<a id="x3-2-file-extension"></a>

### 3.2 File extension

Users *SHOULD* use the `.resolver.json` file extension to name resolver documents.

<a id="mime-type"></a>

<a id="x3-3-mime-type"></a>

### 3.3 MIME type

When transmitting a resolver document over HTTP, users *SHOULD* use the expected `application/json` MIME type (\[[RFC6838](appendix.md#bib-rfc6838)\]) in the `Content-Type` header (\[[RFC1341](appendix.md#bib-rfc1341)\]). Users *SHOULD NOT* use a custom or unexpected MIME type.
