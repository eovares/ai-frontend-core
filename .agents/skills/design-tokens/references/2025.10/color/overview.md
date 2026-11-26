<!-- Design Tokens Color Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-color-20251028/#abstract . Read-only. -->

<a id="abstract"></a>

## Abstract

This document describes the technical specification for design token color values and opacity.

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

The key words *MAY*, *MUST*, and *MUST NOT* in this document are to be interpreted as described in [BCP 14](https://www.rfc-editor.org/info/bcp14) \[[RFC2119](appendix.md#bib-rfc2119)\] \[[RFC8174](appendix.md#bib-rfc8174)\] when, and only when, they appear in all capitals, as shown here.

<a id="introduction"></a>

<a id="x2-introduction"></a>

## 2. Introduction

<a id="color-tokens"></a>

<a id="x2-1-color-tokens"></a>

### 2.1 Color Tokens

Color tokens can be used to represent colors in different color spaces. Colors represented in tokens can then be converted to other color spaces by translation tools.

Generally speaking, this module uses [CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/) for reference to concepts and terminology. [CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/) is a W3C Working Draft and is not a final specification. It is subject to change and may not be implemented in all browsers or platforms.

<a id="issue-container-generatedID"></a>

> <a id="h-ednote"></a>
>
> Editor's note: Why CSS Color Module Level 4?
>
> > Color is a complex topic. [CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/) provides a comprehensive baseline:
> >
> > - It provides a definition of common color spaces, including gamuts and component coordinates
> > - It gives technical specifications for translating colors between color spaces
> > - Its authors are experts in the field of color science
> > - As a spec it must reach an extremely high standard of implementability and precision
> >
> > Using this spec as a reference allows us to focus on the design and implementation of the tokens themselves, rather than the underlying color science.
> >
> > It is not an endorsement of CSS as a default implementation for color tokens.
