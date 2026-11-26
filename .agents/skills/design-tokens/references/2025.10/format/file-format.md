<!-- Design Tokens Format Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/#file-format . Read-only. -->

<a id="file-format"></a>

<a id="x4-file-format"></a>

## 4. File format

Design token files are JSON ([https://www.json.org/](https://www.json.org/)) files that adhere to the structure described in this specification.

JSON was chosen as an interchange format on the basis of:

- Broad support in many programming languages' standard libraries. This is expected to lower barriers to entry for developers writing software that supports design token files.
- Current popularity and widespread use. This is expected to lower the learning curve as many people will already be familiar with JSON.
- Being text-based (rather than binary) allows hand-editing design token files without needing specialized software other than a basic text editor. It also means the files are somewhat human-readable.

<a id="media-type-mime-type"></a>

<a id="x4-1-media-type-mime-type"></a>

### 4.1 Media type (MIME type)

When serving design token files via HTTP / HTTPS or in any other scenario where a media type (formerly known as MIME type) needs to be specified, the following MIME type *SHOULD* be used for design token files:

- `application/design-tokens+json`

However, since every design token file is a valid JSON file, they *MAY* be served using the JSON media type: `application/json`. The above, more specific media type is preferred and *SHOULD* be used wherever possible.

Tools that can open design token files *MUST* support both media types.

<a id="file-extensions"></a>

<a id="x4-2-file-extensions"></a>

### 4.2 File extensions

When saving design token files on a local file system, it can be useful to have a distinct file extension as this makes them easier to spot in file browsers. It may also help to associate a file icon and a preferred application for opening those files. The following file extensions are recommended by this spec:

- `.tokens`
- `.tokens.json`

The former is more succinct. However, until this format is widely adopted and supported, the latter might be useful to make design token files open in users' preferred JSON editors.

Tools that can open design token files *MAY* filter available files (e.g. in an open file dialog) to only show ones using those extensions. It is recommended to also provide users with a way of opening files that do not use those extensions (e.g. a "show all files" option or similar).

Tools that can save design token files *SHOULD* append one of the recommended file extensions to the filename when saving.

<a id="issue-container-generatedID"></a>

> <a id="h-ednote"></a>
>
> Editor's note: JSON schema
>
> The group is currently exploring the addition of a JSON Schema to support the spec.

<a id="issue-container-generatedID-0"></a>

> <a id="h-ednote-0"></a>
>
> Editor's note: JSON file size limitations
>
> A concern about file size limitations of JSON files was raised by one of the vendors. The working group continues to gather feedback about any limitations the JSON format imposes.
