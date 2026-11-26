<!-- Design Tokens Resolver Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/#abstract . Read-only. -->

<a id="abstract"></a>

## Abstract

This specification extends the [format](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/) and describes a method to work with [design tokens](https://www.designtokens.org/) in multiple contexts (such as “light mode” and “dark mode” color themes).

<a id="sotd"></a>

## Status of This Document

This specification was published by the [Design Tokens Community Group](https://www.w3.org/groups/cg/design-tokens). It is not a W3C Standard nor is it on the W3C Standards Track. Please note that under the [W3C Community Final Specification Agreement (FSA)](https://www.w3.org/community/about/agreements/final/) other conditions apply. Learn more about [W3C Community and Business Groups](https://www.w3.org/community/).

This section describes the status of this document at the time of its publication. Other documents may supersede this document. A list of current W3C Community Group reports and the latest revision of this report can be found in the W3C Community Group reports index at [https://www.w3.org/community/reports/](https://www.w3.org/community/reports/).

This document was published by the DTCG as a [Candidate Recommendation](https://www.w3.org/policies/process/#RecsCR) following the definitions provided by the W3C process. Contributions to this draft are governed by [Community Contributor License Agreement (CLA)](https://www.w3.org/community/about/process/cla), as specified by the [W3C Community Group Process](https://www.w3.org/community/about/process/#cgroups).

While not a W3C recommendation, this classification is intended to clarify that, after extensive consensus-building, this specification is intended for implementation.

**This specification is considered stable**. Further updates will be provided in superseding specifications.

[GitHub Issues](https://github.com/design-tokens/community-group/issues/) are preferred for discussion of this specification.

<a id="introduction"></a>

<a id="x1-introduction"></a>

## 1. Introduction

*This section is non-normative.*

Consumers of design tokens often need to express alternate values that apply in different contexts. Such examples include, but are not limited to:

- **Theming**, such as light mode, dark mode, and high contrast color modes
- **Sizing**, such as mobile (small), tablet (medium), desktop (large)
- **Accessibility mode**, such as reduced motion, colorblindness, etc.

However, these alternate contexts are susceptible to [combinatorial explosion](https://en.wikipedia.org/wiki/Combinatorial_explosion), making storage and management unwieldy.

This format describes a mechanism for deduplicating all repeat values of tokens across all contexts as well as enumerating all permutations of contexts.

<a id="conformance"></a>

<a id="x8-conformance"></a>

## 8. Conformance

As well as sections marked as non-normative, all authoring guidelines, diagrams, examples, and notes in this specification are non-normative. Everything else in this specification is normative.

The key words *MAY*, *MUST*, *MUST NOT*, *SHOULD*, and *SHOULD NOT* in this document are to be interpreted as described in [BCP 14](https://www.rfc-editor.org/info/bcp14) \[[RFC2119](appendix.md#bib-rfc2119)\] \[[RFC8174](appendix.md#bib-rfc8174)\] when, and only when, they appear in all capitals, as shown here.

Tools implementing the Resolver Specification *MUST*:

- **Support the Resolution Process**: Implement the [resolution logic](resolution-logic.md#resolution-logic) as defined, including input validation, base set flattening, modifier application, aliasing, and conflict resolution.
- **Validate Inputs**: Ensure that provided modifier inputs match the defined modifiers and acceptable values.
- **Resolve Aliases Correctly**: Handle [token references](../format/aliases-references.md#aliases-references) accurately, including recursive references and detection of circular dependencies.
- **Preserve Token Properties**: Maintain additional token properties (e.g., [$extensions](syntax.md#extensions)) throughout the resolution process.
- **Handle Errors Gracefully**: Provide meaningful error messages for issues like invalid inputs or circular references.
