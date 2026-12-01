Logical: BeModelScoreResultBelrai
Parent: Base
Id: BeModelScoreResultBelrai
Title: "BeScoreResultBelRAI model"
Description: "Logical model for the BeScoreResultBelRAI CareSet - the results of a BelRAI evaluation (scores on scales, CAPs and screeners) of a patient."
Characteristics: #can-be-target

// Faithful transposition of the element table of CareSet BeScoreResultBelRAI V0.1 (24/09/2026, NL and FR; the tables agree).
// *TODO* source document extension: the link and version have to be confirmed first.

// NL: Identifier van de BelRAI-evaluatie. / FR: Identifiant de l'évaluation BelRAI.
* identifier 1..* Identifier "Identifier of the BelRAI evaluation"

// NL: De patiënt waarbij de BelRAI-evaluatie wordt afgenomen. / FR: Le patient auprès duquel l'évaluation BelRAI est réalisée.
* patient 1..1 Reference "The patient the BelRAI evaluation is taken for"

// NL: Zorgprofessional of organisatie verantwoordelijk voor het uitvoeren van de BelRAI-evaluatie.
// FR: Professionnel de soins ou organisation responsable de la réalisation de l'évaluation BelRAI.
* evaluator 0..* Reference "Care professional or organization responsible for taking the BelRAI evaluation"

// NL: Recorder is de persoon of het systeem dat de beoordeling in het dossier registreert (datainvoerder).
// FR: Le recorder est la personne ou le système qui enregistre l'évaluation dans le dossier (encodeur de données).
// Business rule: the recorder is always the same person as the performer.
* recorder 1..1 Reference "The person or system that records the evaluation in the record - the same care provider, another collaborator, or the software itself when recording is automatic"

// NL: Datum waarop de BelRAI evaluatie finaal wordt ingegeven in het systeem.
// FR: Date à laquelle l'évaluation BelRAI est finalement encodée dans le système.
* recordedDate 1..1 dateTime "Date the BelRAI evaluation was finally entered in the system"

// NL: Datum van het eindpunt van de observatie- en/of referentieperiode voor alle informatie die bij de beoordeling wordt verzameld.
// FR: Date de fin de la période d'observation et/ou de référence pour toutes les informations recueillies lors de l'évaluation.
* observationDate 1..1 dateTime "End date of the observation and/or reference period for all information collected during the evaluation"

// NL: Dit is een gestandaardiseerd assessment-formulier (vragenlijst) voor een specifieke zorgsector of doelgroep.
// FR: Il s'agit d'un formulaire d'évaluation standardisé (questionnaire) destiné à un secteur de soins ou à un groupe cible spécifique.
* instrumentType 0..1 CodeableConcept "Standardised assessment form for a care sector or target group, for example Home Care or Palliative Care" "Value set in the CareSet: VS_BelRAI_Instrument_Category"

// NL: Mechanisme in FHIR om verschillende observaties te groeperen. / FR: Mécanisme dans FHIR permettant de regrouper différentes observations.
* hasMember 0..* Reference "Groups the separate observations"

// NL: De categorie van de medische evaluatie. Voor een BelRAI-evaluatie is dit steeds de waarde “BelRAI”.
// FR: La catégorie de l'évaluation médicale. Pour une évaluation BelRAI, il s'agit toujours de la valeur « BelRAI ».
* belraiCategory 0..1 CodeableConcept "The category of the medical evaluation, always BelRAI" "Value set in the CareSet: VS_BelRAI_Category"

// NL: Dit identificeert de zorgschaal of de CAP. / FR: Ceci identifie l'échelle de soins ou le CAP.
* code 1..1 CodeableConcept "Identifies the scale, the CAP or the BelRAI Screener module" "Value sets in the CareSet: VS_BelRAI_Scale_Code, VS_BelRAI_CAP_Code, VS_BelRAI_Screener_Scores_Code (also written VS_BelRAI_Screener_Code)"

// NL: Het mogelijke scorebereik van de schaal (bv. 0–12). / FR: L'intervalle de score possible de l'échelle (p. ex. 0–12).
* minMax 0..1 Range "The possible score range of the scale, for example 0-12"

// NL: De (berekende) schaal-score als getal met eenheid ... In FHIR kan value vele vormen bevatten. Deze veelzijdigheid wordt overgenomen in dit profiel.
// FR: Le score (calculé) de l'échelle sous forme de nombre avec unité ... En FHIR, value peut prendre de nombreuses formes. Cette polyvalence est reprise dans ce profil.
// Business rules: the score for a scale, the number in the code (-, 1, 2) for a CAP, empty for the Palliative Screener.
// *TODO* the CareSet maps this to Observation.ValueCode, which does not exist.
* value[x] 0..1 Quantity or CodeableConcept or string or boolean or integer or Range or Ratio or SampledData or time or dateTime or Period "The (calculated) score of the scale, or the result of the CAP or screener module"

// NL: Status van de observatie (van een zorgschaal of CAP of totaalscore). / FR: Statut de l'observation (d'une échelle de soins, d'un CAP ou d'un score total).
* status 1..1 code "Status of the observation, final by default" "Value set in the CareSet: VS_Status - final | entered-in-error"

// NL: Het CAP-domein waaronder de observatie valt (bv. Functioneel presteren).
// FR: Le domaine CAP dont relève l'observation (p. ex. Performance fonctionnelle).
* domain 0..* CodeableConcept "The CAP domain the observation belongs to, for example Functional Performance" "Value set in the CareSet: VS_BelRAI_CAP_Domain_Category"

// NL: Hoe de observatie bekomen is. / FR: Comment l'observation a été obtenue.
* method 0..1 CodeableConcept "How the observation was obtained" "Value set in the CareSet: VS_ClinicalAssessmentScales_method"

// NL: Dit is de beschrijving die bij de waarde van de score hoort. / FR: Il s'agit de la description qui correspond à la valeur du score.
// *TODO* the CareSet maps this to Observation.Code.Display 0..*; display is 0..1 and describes the code, not the value.
* codeDisplay 0..* string "The description that goes with the value of the score, and the description of the screener modules"

// NL: Dit is de conclusie die wordt getrokken bij de totale score. / FR: Il s'agit de la conclusion tirée à partir du score total.
* interpretation 0..* CodeableConcept "The conclusion drawn from the total score"

// NL: Vrije tekst veld. / FR: Champ de texte libre.
* note 0..* Annotation "Free text field"
