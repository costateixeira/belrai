// The GET sample of the CARE-01 BelRAI FHIR API, as standalone resources and with the elements the CareSet requires.
RuleSet: BelraiCommon
* status = #final
* category[belrai] = BeCSBelraiScore#BelRAI
* subject.identifier.system = "https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin"
* subject.identifier.value = "85010112345"
* subject.display = "John Smith"
* extension[recordedDate].valueDateTime = "2026-04-02T10:15:00+02:00"
* extension[recorder].valueReference.display = "Jan Janssens, Nurse - Sint-Maria Hospital"
* performer.display = "Jan Janssens, Nurse - Sint-Maria Hospital"
* identifier.system = "https://api.ehealth.fgov.be/belrai/v1/evaluations"
* identifier.value = "292"

Instance: belrai-assessment
InstanceOf: BeBelraiAssessment
Usage: #example
Title: "BelRAI evaluation"
* insert BelraiCommon
* effectiveDateTime = "2026-04-01T09:00:00+02:00"
* code = BeCSBelraiScore#HC
* hasMember[0] = Reference(belrai-sbmi)
* hasMember[1] = Reference(belrai-cadl)

// The scores carry the date as effectivePeriod.end (BeScoreResult requires a period); the API sends effectiveDateTime.
Instance: belrai-sbmi
InstanceOf: BeScoreResultBelrai
Usage: #example
Title: "BelRAI scale: Body Mass Index"
* insert BelraiCommon
* effectivePeriod.end = "2026-04-01T09:00:00+02:00"
* code = BeCSBelraiScore#sBMI
* valueQuantity = 28.5 'kg/m2'
* interpretation = BeCSBelraiScore#sBMI_interval_27_30

Instance: belrai-cadl
InstanceOf: BeScoreResultBelrai
Usage: #example
Title: "BelRAI CAP: activities of daily living"
* insert BelraiCommon
* effectivePeriod.end = "2026-04-01T09:00:00+02:00"
* category[capDomain] = BeCSBelraiScore#FunctionalPerformance
* code = BeCSBelraiScore#cADL
* valueInteger = 2
* interpretation = BeCSBelraiScore#cADL_2
