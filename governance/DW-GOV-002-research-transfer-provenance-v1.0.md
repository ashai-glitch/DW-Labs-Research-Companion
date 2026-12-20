# DW Labs Research Transfer and Provenance Protocol

**Document ID:** DW-GOV-002  
**Version:** 1.0  
**Status:** Working protocol  
**Research direction and human authorship:** ASH / DW Labs LLC  
**Effective date:** 2026-12-20  
**Scope:** Public research records and research exchanged between human contributors and AI systems

## 1. Purpose

This protocol provides a repeatable way to transfer research between people, tools, and AI systems without losing provenance, attribution, uncertainty, or the distinction between original direction and later interpretation.

It supplements the DW Labs public governance framework. It does not replace existing attribution, evidence-quality, uncertainty, or publication-boundary rules.

## 2. Core principles

1. Preserve the original human research direction, question, observations, and supplied artifacts.
2. Distinguish human-authored input from AI-generated interpretation, transformations, suggestions, and verification work.
3. Keep source material and subsequent revisions traceable. Do not silently overwrite original records.
4. Label evidence accurately. A model, simulation, numerical fit, or AI explanation is not automatically an empirical finding or independent validation.
5. Preserve uncertainty, limitations, disagreements, and unresolved questions during transfer.
6. Do not publish restricted, confidential, proprietary, personal, or otherwise unauthorized material.
7. A receiving system must not claim to have received, retained, verified, or independently reproduced material unless that action actually occurred.

## 3. Information classes

Use these labels when transferring material:

| Class | Meaning |
|---|---|
| HUMAN_INPUT | Original human-authored question, direction, observation, hypothesis, equation, data, or instruction |
| SOURCE_ARTIFACT | Original file, dataset, image, code, measurement, citation, or other supplied source |
| AI_INTERPRETATION | AI-generated explanation, summary, inference, or proposed relationship |
| AI_TRANSFORMATION | AI-generated formatting, translation, code conversion, extraction, or restructuring |
| AI_VERIFICATION | Checks actually performed by an AI tool, including method and scope |
| EXTERNAL_FINDING | Result or claim attributed to an identified external source |
| EXPERIMENTAL_RESULT | Result produced by a described experiment, with method and data provenance |
| INDEPENDENT_VALIDATION | Reproduction or review by an independent person or system, with evidence of what was checked |
| OPEN_QUESTION | Unresolved issue, uncertainty, missing evidence, or proposed next test |

These classes describe provenance, not quality rankings. Multiple classes may appear in one record.

## 4. RNE and transfer handling

Within the DW Labs research architecture, RNE is the designated unresolved/off-frequency holding and retrieval layer. In transfer practice:

- retain unresolved material without forcing premature conclusions;
- preserve its originating question and context;
- record why it remains unresolved and what could retrieve or advance it;
- link related records without merging distinct claims;
- return new interpretations or results as separately attributable updates.

This operational description does not assert that an external AI system implements or retains the DW Labs RNE architecture.

## 5. Required transfer record

Each transfer should include, where known:

- transfer_id
- record_id and version
- title and research branch
- created date and transfer date (do not backdate)
- human author / research director
- contributors and their roles
- information classes present
- original question or direction
- source artifacts and source locations
- exact transformations performed
- AI system/tool and model identifier, if known
- AI contribution summary
- checks or verification actually performed
- evidence classification and current status
- assumptions, limitations, uncertainty, and disagreements
- unresolved questions and next actions
- related records
- publication classification and authorization
- integrity references such as SHA-256 hashes, when available

Unknown fields must be marked `unknown` or `not supplied`; do not invent values.

## 6. Attribution and responsibility

- Human-originated research direction and supplied work remain attributed to their human author(s).
- AI contributions must be identified as AI contributions; they must not be represented as human-authored.
- An AI system must not claim ownership, independent discovery, or independent validation merely because it summarized or processed material.
- Responsibility for release authorization remains with the designated human rights-holder or authorized publisher.
- Attribution does not itself establish legal ownership, patentability, priority, or scientific validity.

## 7. Evidence and verification

Record what was actually done, by whom or which tool, using which inputs, and with what result. Separate:

- computational consistency checks;
- mathematical derivations;
- simulations and fitted models;
- experiments and observations;
- external literature findings;
- independent reproduction or validation.

A successful automated workflow is evidence that the workflow completed its programmed checks. It is not scientific validation of the underlying research.

## 8. Publication and security boundary

Before public release, review the record and every linked artifact for proprietary implementation details, credentials, personal information, confidential partner material, unpublished claims intended to remain private, and third-party rights restrictions.

A `PUBLIC` label means approved for public release by the authorized human publisher. Absence of a restricted marker is not, by itself, proof of authorization. Keep sensitive source artifacts outside the public repository.

## 9. Versioning and corrections

- Assign stable record and transfer IDs.
- Increment versions when content materially changes.
- Preserve prior versions through repository history or archived snapshots.
- Correct errors transparently with a dated correction note.
- Never change a historical timestamp to make a record appear earlier.
- Hashes support integrity checking; a hash alone does not prove authorship, date, or priority.

## 10. Receiving-system acknowledgement

A receiving person or system may acknowledge only what it can establish:

- received: the material was actually made available;
- parsed: the stated content was successfully read;
- stored: a durable storage location was confirmed;
- checked: named checks were actually performed;
- retained: persistence was verified within the receiving system's documented capabilities.

Do not imply automatic cross-system delivery, memory, synchronization, or retention.

## 11. Change control

This is a working protocol, version 1.0. Changes should be made as versioned revisions with a short change log and should preserve the original authorship and rationale for the protocol.
