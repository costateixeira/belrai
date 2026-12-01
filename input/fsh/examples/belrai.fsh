// A BelRAI evaluation with two results, as the profiles require. Another patient than the API samples in api-proposed/.
RuleSet: BelraiCommon
* status = #final
* category[belrai] = BeCSBelraiScore#BelRAI
* subject.identifier.system = "https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin"
* subject.identifier.value = "92030412345"
* subject.display = "Marie Peeters"
* extension[recordedDate].valueDateTime = "2026-04-02T10:15:00+02:00"
* extension[recorder].valueReference.display = "Jan Janssens, Nurse - Sint-Maria Hospital"
* performer.display = "Jan Janssens, Nurse - Sint-Maria Hospital"
* identifier.system = "https://api.ehealth.fgov.be/belrai/v1/evaluations"
* identifier.value = "155"

Instance: belrai-assessment
InstanceOf: BeBelraiAssessment
Usage: #example
Title: "BelRAI evaluation"
* insert BelraiCommon
* effectivePeriod.start = "2026-04-01T09:00:00+02:00"
* effectivePeriod.end = "2026-04-01T09:00:00+02:00"
* code = BeCSBelraiScore#HC
* hasMember[0] = Reference(belrai-sbmi)
* hasMember[1] = Reference(belrai-cadl)

// The evaluation and the scores carry the date as effectivePeriod, start = end; the API sends effectiveDateTime.
Instance: belrai-sbmi
InstanceOf: BeScoreResultBelrai
Usage: #example
Title: "BelRAI scale: Body Mass Index"
* insert BelraiCommon
* effectivePeriod.start = "2026-04-01T09:00:00+02:00"
* effectivePeriod.end = "2026-04-01T09:00:00+02:00"
* code = BeCSBelraiScore#sBMI
* valueQuantity = 28.5 'kg/m2'
* interpretation = BeCSBelraiScore#sBMI_interval_27_30

Instance: belrai-cadl
InstanceOf: BeScoreResultBelrai
Usage: #example
Title: "BelRAI CAP: activities of daily living"
* insert BelraiCommon
* effectivePeriod.start = "2026-04-01T09:00:00+02:00"
* effectivePeriod.end = "2026-04-01T09:00:00+02:00"
* category[capDomain] = BeCSBelraiScore#FunctionalPerformance
* code = BeCSBelraiScore#cADL
* valueInteger = 2
* interpretation = BeCSBelraiScore#cADL_2
