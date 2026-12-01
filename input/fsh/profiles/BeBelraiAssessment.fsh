Profile: BeBelraiAssessment
Parent: Observation
Id: be-belrai-assessment
Title: "BeBelraiAssessment"
Description: "A final BelRAI evaluation of a patient, grouping the results of its scales, CAPs and screener modules."
* ^status = #draft

// The CareSet groups the results with a FHIR document. The CARE-01 BelRAI FHIR API sends this parent Observation.
// *TODO* ask at the meeting: document, parent Observation, or both?
* identifier 1..* MS
* identifier ^short = "Identifier of the BelRAI evaluation"
* status MS
* status from BeVSObservationStatusBelrai (required)
* category MS
* category ^slicing.discriminator.type = #value
* category ^slicing.discriminator.path = "$this"
* category ^slicing.rules = #open
* category contains belrai 0..1 MS
* category[belrai] = BeCSBelraiScore#BelRAI
* category[belrai] ^short = "BelRAI evaluation"
// *TODO* not bound yet: the API puts the instrument here (HC).
* code MS
* code 1..1
* subject 1..1 MS
* subject only Reference(BePatient)
* effective[x] 1..1 MS
* effective[x] only Period
* effective[x] ^short = "End of the observation or reference period"
* performer MS
* performer only Reference(BePractitioner or BePractitionerRole or BeOrganization)
* extension contains BeExtRecorder named recorder 1..1 MS
* extension contains BeExtRecordedDate named recordedDate 1..1 MS
* hasMember 1..* MS
* hasMember only Reference(BeScoreResultBelrai)
* note MS
