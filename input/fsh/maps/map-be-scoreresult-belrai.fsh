// Generated from mappings/BeModelScoreResultBelrai-be-scoreresult-belrai.csv - do not edit, regenerate with: python tools/generate-conceptmaps.py
Instance: map-be-scoreresult-belrai
InstanceOf: ConceptMap
Usage: #definition
Title: "BeModelScoreResultBelrai to be-scoreresult-belrai mapping"
Description: "Mapping from the BeModelScoreResultBelrai logical model to the be-scoreresult-belrai profile"
* url = "https://www.ehealth.fgov.be/standards/fhir/core-clinical/ConceptMap/map-be-scoreresult-belrai"
* name = "MapBeScoreresultBelrai"
* status = #draft
* experimental = false
* group[+]
  * source = "https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/BeModelScoreResultBelrai"
  * target = "https://www.ehealth.fgov.be/standards/fhir/core-clinical/StructureDefinition/be-scoreresult-belrai"
  * insert ConceptMapElementWithComment(identifier, Identifier, identifier, identifier, equivalent, 1..* as in the CareSet. The API's contained scores carry no identifier.)
  * insert ConceptMapElement(patient, Patient, subject, subject, equivalent)
  * insert ConceptMapElementWithComment(evaluator, Evaluator, performer, performer, equivalent, 0..*. Business rule: the recorder is the same person as the performer.)
  * insert ConceptMapElementWithComment(recorder, Recorder, extension:recorder, recorder, equivalent, BeExtRecorder 1..1 in the draft (chosen 25/11/2026\, for WG review\). OPEN: the CareSet allows the software itself\, BeExtRecorder does not. The API sends no recorder.)
  * insert ConceptMapElementWithComment(recordedDate, Recorded Date, extension:recordedDate, recordedDate, equivalent, BeExtRecordedDate 1..1 in the draft (chosen 25/11/2026\, for WG review\). The API sends the upload date in issued.)
  * insert ConceptMapElementWithComment(observationDate, Observation Date, effective[x], effective[x], equivalent, effectivePeriod with start = end\, because the profile derives from BeScoreResult\, which requires a period (chosen 01/12/2026\, TODO\); an open start breaks date search. The CareSet and the API use a dateTime.)
  * insert ConceptMapElementUnmatched(instrumentType, Instrumenttype, OPEN: category in the CareSet; code and method of the parent in the API\, and not on the score.)
  * insert ConceptMapElementWithComment(hasMember, hasMember, hasMember, hasMember, equivalent, OPEN: the CareSet groups regular evaluations with a FHIR document\, the API with a parent Observation (BeBelraiAssessment\).)
  * insert ConceptMapElementWithComment(belraiCategory, BelRAI Category, category:belrai, category, equivalent, Fixed BelRAI. The API sends survey\, without a system.)
  * insert ConceptMapElementWithComment(code, Code van de Zorgschaal\, CAP\, BelRAI Screener of evaluatieschaal, code, code, equivalent, Required binding to BeVSBelraiScore\, because BeScoreResult binds code required. OPEN: the code of the screener total is a placeholder in the CareSet.)
  * insert ConceptMapElementWithComment(minMax, Min-Max, referenceRange, referenceRange, equivalent, 0..1. The API does not send it.)
  * insert ConceptMapElementWithComment(value[x], Value/Score, value[x], value[x], equivalent, The CareSet says Observation.ValueCode\, which does not exist. Number for a CAP\, with the coded result in interpretation (chosen 25/11/2026\, for WG review\). All data types stay open.)
  * insert ConceptMapElementWithComment(status, Status, status, status, equivalent, ASSUMED: required binding to final and entered-in-error.)
  * insert ConceptMapElementWithComment(domain, Domein, category:capDomain, category, equivalent, ASSUMED: required binding on the slice. OPEN: neither source says which domain a CAP belongs to.)
  * insert ConceptMapElementWithComment(method, Method, method, method, equivalent, Not bound: the CareSet gives no content for VS_ClinicalAssessmentScales_method. The API puts the instrument here.)
  * insert ConceptMapElementUnmatched(codeDisplay, Observation.Code.Display, display is 0..1 and describes the code. The description of a value goes in interpretation. A change of the CareSet is needed.)
  * insert ConceptMapElementWithComment(interpretation, Observation.Interpretation, interpretation, interpretation, equivalent, ASSUMED: extensible binding to BeVSBelraiResult\, replacing the base value set.)
  * insert ConceptMapElement(note, Note, note, note, equivalent)
