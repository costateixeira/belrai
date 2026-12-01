Profile: BeScoreResultBelrai
Parent: BeScoreResult
Id: be-scoreresult-belrai
Title: "BeScoreResultBelRAI"
Description: "The result of one BelRAI scale, CAP or screener module for a patient, from a final BelRAI evaluation."
* ^status = #draft

// Derived from BeScoreResult. This needs, in core-clinical:
// - BeVSScore to include BeVSBelraiScore (code is bound required to be-vs-score);
// - the preferred category binding of BeScoreResult (PR #177), for the BelRAI category.
// *TODO* CareSet source document and BeSafeShare extensions, once the document link and version are confirmed.

// Identifier - 1..* (as BeScoreResult)
// Patient - 1..1
* subject only Reference(BePatient)
// Evaluator - 0..*
* performer only Reference(BePractitioner or BePractitionerRole or BeOrganization)
// Recorder - 1..1 and Recorded Date - 1..1: the be-core extensions of BeScoreResult.
// Business rule: the recorder is the same person as the performer.
// *TODO* the CareSet also allows the software itself; BeExtRecorder does not (same question as BeScoreResult, #158).
// Observation Date - 1..1
// *TODO* the CareSet and the CARE-01 API use a dateTime (effectiveDateTime); BeScoreResult requires a period.
// For now the date is effectivePeriod.end. Ask at the meeting: change the API, or change BeScoreResult.
// Send effectivePeriod.start with the same value: with an open start, date searches (date=le...) match every result
// and _sort=date has nothing to sort on (tested on HAPI FHIR).
* effectivePeriod.end 1..1 MS
* effectivePeriod.end ^short = "Observation Date: the end of the observation or reference period"
// Instrumenttype - 0..1
// *TODO* not mapped yet: category (CareSet) or not carried on the score (API).
* category ^slicing.discriminator.type = #value
* category ^slicing.discriminator.path = "$this"
* category ^slicing.rules = #open
* category contains belrai 0..1 MS and capDomain 0..* MS
// hasMember - 0..* (the screener total groups its modules)
* hasMember only Reference(BeScoreResultBelrai)
// BelRAI Category - 0..1, always BelRAI
* category[belrai] = BeCSBelraiScore#BelRAI
* category[belrai] ^short = "BelRAI evaluation"
// Code - 1..1
// Required: BeScoreResult binds code required to be-vs-score, so a child profile cannot be extensible.
// *TODO* the CareSet's code for the screener total is still a placeholder; it must be added to BeCSBelraiScore.
* code 1..1
* code from BeVSBelraiScore (required)
// Min-Max - 0..1 (as BeScoreResult)
* referenceRange ^short = "The possible score range of the scale"
// Value/Score - 0..1: the score of a scale, the number in the result code of a CAP, empty for the Palliative Screener.
// The CareSet keeps every data type.
* value[x] ^short = "The score of the scale or module, or the number of the CAP result (2 for cADL_2)"
// Status - 1..1
* status from BeVSObservationStatusBelrai (required)
// Domein - 0..*
* category[capDomain] from BeVSBelraiCAPDomain (required)
* category[capDomain] ^short = "The CAP domain"
// Method - 0..1 (as BeScoreResult). The CareSet names VS_ClinicalAssessmentScales_method without giving its content: not bound.
// Observation.Code.Display - 0..*: cannot be represented. The description of a value goes in interpretation.
// Interpretation - 0..*: the coded result (cADL_2), or the conclusion as text.
* interpretation from BeVSBelraiResult (extensible)
* interpretation ^short = "The result as a code (cADL_2) or text: what the score means"
// Note - 0..* (as BeScoreResult)
