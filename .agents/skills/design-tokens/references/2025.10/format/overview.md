<!-- Design Tokens Format Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/#abstract . Read-only. -->

<a id="abstract"></a>

## Abstract

This document describes the technical specification for a file format to exchange design tokens between different tools.

<a id="sotd"></a>

## Status of This Document

This specification was published by the [Design Tokens Community Group](https://www.w3.org/groups/cg/design-tokens). It is not a W3C Standard nor is it on the W3C Standards Track. Please note that under the [W3C Community Final Specification Agreement (FSA)](https://www.w3.org/community/about/agreements/final/) other conditions apply. Learn more about [W3C Community and Business Groups](https://www.w3.org/community/).

This section describes the status of this document at the time of its publication. Other documents may supersede this document. A list of current W3C Community Group reports and the latest revision of this report can be found in the W3C Community Group reports index at [https://www.w3.org/community/reports/](https://www.w3.org/community/reports/).

This document was published by the DTCG as a [Candidate Recommendation](https://www.w3.org/policies/process/#RecsCR) following the definitions provided by the W3C process. Contributions to this draft are governed by [Community Contributor License Agreement (CLA)](https://www.w3.org/community/about/process/cla), as specified by the [W3C Community Group Process](https://www.w3.org/community/about/process/#cgroups).

While not a W3C recommendation, this classification is intended to clarify that, after extensive consensus-building, this specification is intended for implementation.

**This specification is considered stable**. Further updates will be provided in superseding specifications.

[GitHub Issues](https://github.com/design-tokens/community-group/issues/) are preferred for discussion of this specification.

<a id="conformance"></a>

<a id="x1-conformance"></a>

## 1. Conformance

As well as sections marked as non-normative, all authoring guidelines, diagrams, examples, and notes in this specification are non-normative. Everything else in this specification is normative.

The key words *MAY*, *MUST*, *MUST NOT*, *SHOULD*, and *SHOULD NOT* in this document are to be interpreted as described in [BCP 14](https://www.rfc-editor.org/info/bcp14) \[[RFC2119](appendix.md#bib-rfc2119)\] \[[RFC8174](appendix.md#bib-rfc8174)\] when, and only when, they appear in all capitals, as shown here.

<a id="introduction"></a>

<a id="x2-introduction"></a>

## 2. Introduction

*This section is non-normative.*

Design tokens are a methodology for expressing design decisions in a platform-agnostic way so that they can be shared across different disciplines, tools, and technologies. They help establish a common vocabulary across organizations.

There is a growing ecosystem of tools for design system maintainers and consumers that incorporate design token functionality, or would benefit from doing so:

- <a id="ref-for-dfn-design-tool-1"></a>[Design tools](terminology.md#dfn-design-tool) have begun allowing designers to label and reference shared values for design properties like colors and sizes.
- <a id="ref-for-dfn-translation-tool-1"></a>[Translation tools](terminology.md#dfn-translation-tool) exist that can convert source design token data into platform-specific source code that can directly be used by developers.
- <a id="ref-for-dfn-documentation-tool-1"></a>[Documentation tools](terminology.md#dfn-documentation-tool) can display design token names rather than the raw values in design specs and style guides.

It is often desirable for design system teams to integrate such tools together, so that design token data can flow between design and development tools.

For example:

- Extracting design tokens from design files and feeding them into <a id="ref-for-dfn-translation-tool-2"></a>[translation tools](terminology.md#dfn-translation-tool) to then be converted into platform-specific code
- Maintaining a "single source of truth" for design tokens and automatically keeping design and development tools in sync with it

While many tools now offer APIs to access design tokens or the ability to export design tokens as a file, these are all tool-specific. The burden is therefore on design system teams to create and maintain their own, bespoke "glue" code or workflows. Furthermore, if teams want to migrate to different tools, they will need to update those integrations.

This specification aims to facilitate better interoperability between tools and thus lower the work design system teams need to do to integrate them by defining a standard file format for expressing design token data.
