# BelRAI Score Code System - BelRAI sandbox (core-clinical BelRAI artifacts) v0.1.0

## CodeSystem: BelRAI Score Code System 

This Code system is referenced in the definition of the following value sets:

* [BelRAI CAP Value Set](ValueSet-be-vs-belrai-cap.md)
* [BelRAI CAP Domain Value Set](ValueSet-be-vs-belrai-cap-domain.md)
* [BelRAI Instrument Value Set](ValueSet-be-vs-belrai-instrument.md)
* [BelRAI Result Value Set](ValueSet-be-vs-belrai-result.md)
* [BelRAI Scale Value Set](ValueSet-be-vs-belrai-scale.md)
* [BelRAI Score Value Set](ValueSet-be-vs-belrai-score.md)
* [BelRAI Screener Value Set](ValueSet-be-vs-belrai-screener.md)

-------

 [Description of the above table(s)](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#terminology). 



## Resource Content

```json
{
  "resourceType" : "CodeSystem",
  "id" : "be-cs-belrai-score",
  "language" : "nl",
  "url" : "https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score",
  "version" : "0.1.0",
  "name" : "BeCSBelraiScore",
  "title" : "BelRAI Score Code System",
  "status" : "active",
  "experimental" : false,
  "date" : "2026-12-02T09:43:50+00:00",
  "publisher" : "HL7 Belgium",
  "contact" : [{
    "name" : "HL7 Belgium",
    "telecom" : [{
      "system" : "url",
      "value" : "https://www.hl7belgium.org"
    }]
  }],
  "description" : "BelRAI codes: scales, CAPs and screener modules, their coded results, and the instruments and CAP domains. The `kind` property tells them apart.",
  "jurisdiction" : [{
    "coding" : [{
      "system" : "urn:iso:std:iso:3166",
      "code" : "BE",
      "display" : "Belgium"
    }]
  }],
  "caseSensitive" : true,
  "content" : "complete",
  "count" : 512,
  "property" : [{
    "code" : "kind",
    "description" : "What the code is: scale, cap, screener, result, instrument, cap-domain or category.",
    "type" : "string"
  },
  {
    "code" : "score",
    "description" : "For a result, the scale, CAP or screener module it is a result of.",
    "type" : "code"
  },
  {
    "code" : "low",
    "description" : "Lowest value: of the scale, or of the range a result stands for.",
    "type" : "decimal"
  },
  {
    "code" : "high",
    "description" : "Highest value: of the scale, or of the range a result stands for.",
    "type" : "decimal"
  },
  {
    "code" : "inCareSet",
    "description" : "Whether the CareSet BeScoreResultBelRai lists the code. Not given for results, which the CareSet does not list.",
    "type" : "boolean"
  }],
  "concept" : [{
    "code" : "aHSDELIRIUM",
    "display" : "Delirium Screener (aHSDELIRIUM)",
    "designation" : [{
      "language" : "fr",
      "value" : "Delirium Screener (aHSDELIRIUM)"
    },
    {
      "language" : "de",
      "value" : "Delirium Screener (aHSDELIRIUM)"
    },
    {
      "language" : "en",
      "value" : "Delirium Screener (aHSDELIRIUM)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "aHSDEMENTIA",
    "display" : "Dementia Screener (aHSDEMENTIA)",
    "designation" : [{
      "language" : "fr",
      "value" : "Dementia Screener (aHSDEMENTIA)"
    },
    {
      "language" : "de",
      "value" : "Dementia Screener (aHSDEMENTIA)"
    },
    {
      "language" : "en",
      "value" : "Dementia Screener (aHSDEMENTIA)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "aHSDEPRESSION",
    "display" : "Depression Screener (aHSDEPRESSION)",
    "designation" : [{
      "language" : "fr",
      "value" : "Depression Screener (aHSDEPRESSION)"
    },
    {
      "language" : "de",
      "value" : "Depression Screener (aHSDEPRESSION)"
    },
    {
      "language" : "en",
      "value" : "Depression Screener (aHSDEPRESSION)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "aHSNUTRITION",
    "display" : "Nutrition Screener (aHSNUTRITION)",
    "designation" : [{
      "language" : "fr",
      "value" : "Nutrition Screener (aHSNUTRITION)"
    },
    {
      "language" : "de",
      "value" : "Nutrition Screener (aHSNUTRITION)"
    },
    {
      "language" : "en",
      "value" : "Nutrition Screener (aHSNUTRITION)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "aMAPLE",
    "display" : "Method for Assigning Priority Levels (aMAPLe)",
    "designation" : [{
      "language" : "fr",
      "value" : "Method for Assigning Priority Levels (aMAPLe)"
    },
    {
      "language" : "de",
      "value" : "Method for Assigning Priority Levels (aMAPLe)"
    },
    {
      "language" : "en",
      "value" : "Method for Assigning Priority Levels (aMAPLe)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "rHSADL",
    "display" : "Risk of Adverse Outcomes in the Form of ADL Decline in Hospital (rHSADL)",
    "designation" : [{
      "language" : "fr",
      "value" : "Risk of Adverse Outcomes in the Form of ADL Decline in Hospital (rHSADL)"
    },
    {
      "language" : "de",
      "value" : "Risk of Adverse Outcomes in the Form of ADL Decline in Hospital (rHSADL)"
    },
    {
      "language" : "en",
      "value" : "Risk of Adverse Outcomes in the Form of ADL Decline in Hospital (rHSADL)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "rHSDELIRIUM",
    "display" : "Risk of Delirium in Hospital (rHSDELIRIUM)",
    "designation" : [{
      "language" : "fr",
      "value" : "Risk of Delirium in Hospital (rHSDELIRIUM)"
    },
    {
      "language" : "de",
      "value" : "Risk of Delirium in Hospital (rHSDELIRIUM)"
    },
    {
      "language" : "en",
      "value" : "Risk of Delirium in Hospital (rHSDELIRIUM)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "rHSFALLS",
    "display" : "Falls Risk in Hospital (rHSFALLS)",
    "designation" : [{
      "language" : "fr",
      "value" : "Falls Risk in Hospital (rHSFALLS)"
    },
    {
      "language" : "de",
      "value" : "Falls Risk in Hospital (rHSFALLS)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : false
    }]
  },
  {
    "code" : "rHSPULCER",
    "display" : "Pressure Ulcer Risk Scale in Hospital (rHSPULCER)",
    "designation" : [{
      "language" : "fr",
      "value" : "Pressure Ulcer Risk Scale in Hospital (rHSPULCER)"
    },
    {
      "language" : "de",
      "value" : "Pressure Ulcer Risk Scale in Hospital (rHSPULCER)"
    },
    {
      "language" : "en",
      "value" : "Pressure Ulcer Risk Scale in Hospital (rHSPULCER)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "rHSREADMISSION",
    "display" : "Risk of Readmission in Hospital (rHSREADMISSION)",
    "designation" : [{
      "language" : "fr",
      "value" : "Risk of Readmission in Hospital (rHSREADMISSION)"
    },
    {
      "language" : "de",
      "value" : "Risk of Readmission in Hospital (rHSREADMISSION)"
    },
    {
      "language" : "en",
      "value" : "Risk of Readmission in Hospital (rHSREADMISSION)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sABS",
    "display" : "Aggressive Behaviour Scale (sABS)",
    "designation" : [{
      "language" : "fr",
      "value" : "Aggressive Behaviour Scale (sABS)"
    },
    {
      "language" : "de",
      "value" : "Aggressive Behaviour Scale (sABS)"
    },
    {
      "language" : "en",
      "value" : "Aggressive Behaviour Scale (sABS)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 12
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sADLH",
    "display" : "ADL Hierarchy Scale (sADLH)",
    "designation" : [{
      "language" : "fr",
      "value" : "ADL Hierarchy Scale (sADLH)"
    },
    {
      "language" : "de",
      "value" : "ADL Hierarchy Scale (sADLH)"
    },
    {
      "language" : "en",
      "value" : "ADL Hierarchy Scale (sADLH)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sADLLF",
    "display" : "ADL Long Form Scale (sADLLF)",
    "definition" : "Hogere scores (op een schaal van 0 tot 28) duiden op meer moeilijkheden bij het uitvoeren van activiteiten, een grotere afhankelijkheid of hulpbehoevendheid.",
    "designation" : [{
      "language" : "fr",
      "value" : "ADL Long Form Scale (sADLLF)"
    },
    {
      "language" : "de",
      "value" : "ADL Long Form Scale (sADLLF)"
    },
    {
      "language" : "en",
      "value" : "ADL Long Form Scale (sADLLF)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 28
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sADLSF",
    "display" : "ADL Short Form Scale (sADLSF)",
    "definition" : "Hogere scores (op een schaal van 0 tot 16) duiden op meer moeilijkheden bij het uitvoeren van activiteiten, een grotere afhankelijkheid of hulpbehoevendheid.",
    "designation" : [{
      "language" : "fr",
      "value" : "ADL Short Form Scale (sADLSF)"
    },
    {
      "language" : "de",
      "value" : "ADL Short Form Scale (sADLSF)"
    },
    {
      "language" : "en",
      "value" : "ADL Short Form Scale (sADLSF)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 16
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sAGE",
    "display" : "Age Scale (sAGE)",
    "designation" : [{
      "language" : "fr",
      "value" : "Age Scale (sAGE)"
    },
    {
      "language" : "de",
      "value" : "Age Scale (sAGE)"
    },
    {
      "language" : "en",
      "value" : "Age Scale (sAGE)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sBMI",
    "display" : "Body Mass Index (sBMI)",
    "designation" : [{
      "language" : "fr",
      "value" : "Body Mass Index (sBMI)"
    },
    {
      "language" : "de",
      "value" : "Body Mass Index (sBMI)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sCAGE",
    "display" : "Addictions and Substance Use Scale (sCAGE)",
    "definition" : "Scores van 2 of meer (op een schaal van 0 tot 4) duiden op een potentieel probleem met betrekking tot middelengebruik.",
    "designation" : [{
      "language" : "fr",
      "value" : "Addictions and Substance Use Scale (sCAGE)"
    },
    {
      "language" : "de",
      "value" : "Addictions and Substance Use Scale (sCAGE)"
    },
    {
      "language" : "en",
      "value" : "Addictions and Substance Use Scale (sCAGE)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sCHESS",
    "display" : "Changes in Health, End-stage Disease and Symptoms and Signs Scale (sCHESS)",
    "designation" : [{
      "language" : "fr",
      "value" : "Changes in Health, End-stage Disease and Symptoms and Signs Scale (sCHESS)"
    },
    {
      "language" : "de",
      "value" : "Changes in Health, End-stage Disease and Symptoms and Signs Scale (sCHESS)"
    },
    {
      "language" : "en",
      "value" : "Changes in Health, End-stage Disease and Symptoms and Signs Scale (sCHESS)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sCOMM",
    "display" : "Communication Scale (sCOMM)",
    "designation" : [{
      "language" : "fr",
      "value" : "Communication Scale (sCOMM)"
    },
    {
      "language" : "de",
      "value" : "Communication Scale (sCOMM)"
    },
    {
      "language" : "en",
      "value" : "Communication Scale (sCOMM)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 8
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sCPS",
    "display" : "Cognitive Performance Scale (sCPS)",
    "designation" : [{
      "language" : "fr",
      "value" : "Cognitive Performance Scale (sCPS)"
    },
    {
      "language" : "de",
      "value" : "Cognitive Performance Scale (sCPS)"
    },
    {
      "language" : "en",
      "value" : "Cognitive Performance Scale (sCPS)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sCPS2",
    "display" : "Cognitive Performance Scale 2 (sCPS2)",
    "designation" : [{
      "language" : "fr",
      "value" : "Cognitive Performance Scale 2 (sCPS2)"
    },
    {
      "language" : "de",
      "value" : "Cognitive Performance Scale 2 (sCPS2)"
    },
    {
      "language" : "en",
      "value" : "Cognitive Performance Scale 2 (sCPS2)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 8
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sDIVERT",
    "display" : "Detection of Indicators and Vulnerabilities for Emergency Room Trips Scale (sDIVERT)",
    "definition" : "Hoe hoger de score (op een schaal van 1-6), hoe groter het risico op een ongeplande opname in een spoeddienst binnen 6 maanden na beoordeling.",
    "designation" : [{
      "language" : "fr",
      "value" : "Detection of Indicators and Vulnerabilities for Emergency Room Trips Scale (sDIVERT)"
    },
    {
      "language" : "de",
      "value" : "Detection of Indicators and Vulnerabilities for Emergency Room Trips Scale (sDIVERT)"
    },
    {
      "language" : "en",
      "value" : "Detection of Indicators and Vulnerabilities for Emergency Room Trips Scale (sDIVERT)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sDRS",
    "display" : "Depression Rating Scale (sDRS)",
    "designation" : [{
      "language" : "fr",
      "value" : "Depression Rating Scale (sDRS)"
    },
    {
      "language" : "de",
      "value" : "Depression Rating Scale (sDRS)"
    },
    {
      "language" : "en",
      "value" : "Depression Rating Scale (sDRS)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 14
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sDSI",
    "display" : "Depressive Severity Index (sDSI)",
    "definition" : "Hoe hoger de score (op een schaal van 0-15), hoe meer en hoe frequenter de persoon depressieve symptomen vertoont.",
    "designation" : [{
      "language" : "fr",
      "value" : "Depressive Severity Index (sDSI)"
    },
    {
      "language" : "de",
      "value" : "Depressive Severity Index (sDSI)"
    },
    {
      "language" : "en",
      "value" : "Depressive Severity Index (sDSI)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 15
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sDbSI",
    "display" : "Deafblind Severity Index (sDbSI)",
    "designation" : [{
      "language" : "fr",
      "value" : "Deafblind Severity Index (sDbSI)"
    },
    {
      "language" : "de",
      "value" : "Deafblind Severity Index (sDbSI)"
    },
    {
      "language" : "en",
      "value" : "Deafblind Severity Index (sDbSI)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sFRAILTY",
    "display" : "Frailty Scale (sFrailty)",
    "designation" : [{
      "language" : "fr",
      "value" : "Frailty Scale (sFrailty)"
    },
    {
      "language" : "de",
      "value" : "Frailty Scale (sFrailty)"
    },
    {
      "language" : "en",
      "value" : "Frailty Scale (sFrailty)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sFUNH",
    "display" : "ADL-IADL Functional Hierarchy Scale (sFUNH)",
    "definition" : "Hoe hoger de score (op een schaal van 0-11), hoe meer problemen om ADL- en IADL-taken uit te voeren.",
    "designation" : [{
      "language" : "fr",
      "value" : "ADL-IADL Functional Hierarchy Scale (sFUNH)"
    },
    {
      "language" : "de",
      "value" : "ADL-IADL Functional Hierarchy Scale (sFUNH)"
    },
    {
      "language" : "en",
      "value" : "ADL-IADL Functional Hierarchy Scale (sFUNH)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 11
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sHSADLH",
    "display" : "ADL Hierarchy Scale – Hospital (sHSADLH)",
    "designation" : [{
      "language" : "fr",
      "value" : "ADL Hierarchy Scale – Hospital (sHSADLH)"
    },
    {
      "language" : "de",
      "value" : "ADL Hierarchy Scale – Hospital (sHSADLH)"
    },
    {
      "language" : "en",
      "value" : "ADL Hierarchy Scale – Hospital (sHSADLH)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sHSADLSF",
    "display" : "ADL Scale Short Form – Hospital (sHSADLSF)",
    "definition" : "Hogere scores (op een schaal van 0-16) duiden op meer moeilijkheden bij het uitvoeren van ADL.",
    "designation" : [{
      "language" : "fr",
      "value" : "ADL Scale Short Form – Hospital (sHSADLSF)"
    },
    {
      "language" : "de",
      "value" : "ADL Scale Short Form – Hospital (sHSADLSF)"
    },
    {
      "language" : "en",
      "value" : "ADL Scale Short Form – Hospital (sHSADLSF)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 16
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sHSDRSSF",
    "display" : "Depression Rating Scale Short Form (sHSDRSSF)",
    "definition" : "Hogere scores (op een schaal van 0-6) duiden op de aanwezigheid van meer depressieve symptomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Depression Rating Scale Short Form (sHSDRSSF)"
    },
    {
      "language" : "de",
      "value" : "Depression Rating Scale Short Form (sHSDRSSF)"
    },
    {
      "language" : "en",
      "value" : "Depression Rating Scale Short Form (sHSDRSSF)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sHSPAIN",
    "display" : "Pain Scale - Hospital (sHSPAIN)",
    "designation" : [{
      "language" : "fr",
      "value" : "Pain Scale - Hospital (sHSPAIN)"
    },
    {
      "language" : "de",
      "value" : "Pain Scale - Hospital (sHSPAIN)"
    },
    {
      "language" : "en",
      "value" : "Pain Scale - Hospital (sHSPAIN)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sHSPURS",
    "display" : "Pressure Ulcer Risk Scale - Hospital (sHSPURS)",
    "designation" : [{
      "language" : "fr",
      "value" : "Pressure Ulcer Risk Scale - Hospital (sHSPURS)"
    },
    {
      "language" : "de",
      "value" : "Pressure Ulcer Risk Scale - Hospital (sHSPURS)"
    },
    {
      "language" : "en",
      "value" : "Pressure Ulcer Risk Scale - Hospital (sHSPURS)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 8
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sIADLCH",
    "display" : "IADL Capacity Hierarchy Scale (sIADLCH)",
    "designation" : [{
      "language" : "fr",
      "value" : "IADL Capacity Hierarchy Scale (sIADLCH)"
    },
    {
      "language" : "de",
      "value" : "IADL Capacity Hierarchy Scale (sIADLCH)"
    },
    {
      "language" : "en",
      "value" : "IADL Capacity Hierarchy Scale (sIADLCH)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sMANIA",
    "display" : "Mania Scale (sMANIA)",
    "definition" : "Hogere scores (op een schaal van 0-20) duiden op meer symptomen die gerelateerd zijn aan manie.",
    "designation" : [{
      "language" : "fr",
      "value" : "Mania Scale (sMANIA)"
    },
    {
      "language" : "de",
      "value" : "Mania Scale (sMANIA)"
    },
    {
      "language" : "en",
      "value" : "Mania Scale (sMANIA)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 20
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sPAIN",
    "display" : "Pain Scale (sPAIN)",
    "designation" : [{
      "language" : "fr",
      "value" : "Pain Scale (sPAIN)"
    },
    {
      "language" : "de",
      "value" : "Pain Scale (sPAIN)"
    },
    {
      "language" : "en",
      "value" : "Pain Scale (sPAIN)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sPSSL",
    "display" : "Positive Symptoms Scale Long (sPSSL)",
    "definition" : "Hogere scores (op een schaal van 0-24) duiden op hogere niveaus van positieve symptomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Positive Symptoms Scale Long (sPSSL)"
    },
    {
      "language" : "de",
      "value" : "Positive Symptoms Scale Long (sPSSL)"
    },
    {
      "language" : "en",
      "value" : "Positive Symptoms Scale Long (sPSSL)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 24
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sPSSS",
    "display" : "Positive Symptoms Scale Short (sPSSS)",
    "definition" : "Hogere scores (op een schaal van 0-12) duiden op hogere niveaus van positieve symptomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Positive Symptoms Scale Short (sPSSS)"
    },
    {
      "language" : "de",
      "value" : "Positive Symptoms Scale Short (sPSSS)"
    },
    {
      "language" : "en",
      "value" : "Positive Symptoms Scale Short (sPSSS)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 12
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sPURS",
    "display" : "Pressure Ulcer Risk Scale (sPURS)",
    "designation" : [{
      "language" : "fr",
      "value" : "Pressure Ulcer Risk Scale (sPURS)"
    },
    {
      "language" : "de",
      "value" : "Pressure Ulcer Risk Scale (sPURS)"
    },
    {
      "language" : "en",
      "value" : "Pressure Ulcer Risk Scale (sPURS)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 8
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sRHO",
    "display" : "Risk of Harm to Others Scale (sRHO)",
    "definition" : "Hogere scores (op een schaal van 0-6) duiden op een hoger risico op het toebrengen van schade aan andere personen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Risk of Harm to Others Scale (sRHO)"
    },
    {
      "language" : "de",
      "value" : "Risk of Harm to Others Scale (sRHO)"
    },
    {
      "language" : "en",
      "value" : "Risk of Harm to Others Scale (sRHO)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sRISE",
    "display" : "Revised Index of Social Engagement (sRISE)",
    "definition" : "Hogere scores (op een schaal van 0-6) duiden op een hoger niveau van sociale betrokkenheid.",
    "designation" : [{
      "language" : "fr",
      "value" : "Revised Index of Social Engagement (sRISE)"
    },
    {
      "language" : "de",
      "value" : "Revised Index of Social Engagement (sRISE)"
    },
    {
      "language" : "en",
      "value" : "Revised Index of Social Engagement (sRISE)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sSCI",
    "display" : "Self-care Index (sSCI)",
    "definition" : "Hogere scores (op een schaal van 0-6) duiden op een verminderde capaciteit om voor zichzelf te zorgen door psychiatrische symptomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Self-care Index (sSCI)"
    },
    {
      "language" : "de",
      "value" : "Self-care Index (sSCI)"
    },
    {
      "language" : "en",
      "value" : "Self-care Index (sSCI)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sSOCWD",
    "display" : "Social Withdrawal Scale (sSOCWD)",
    "definition" : "Hogere scores (op een schaal van 0-12) duiden op een ernstigere sociale terugtrekking van de persoon.",
    "designation" : [{
      "language" : "fr",
      "value" : "Social Withdrawal Scale (sSOCWD)"
    },
    {
      "language" : "de",
      "value" : "Social Withdrawal Scale (sSOCWD)"
    },
    {
      "language" : "en",
      "value" : "Social Withdrawal Scale (sSOCWD)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 12
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sSOS",
    "display" : "Severity of Self-harm Scale (sSOS)",
    "definition" : "Hogere scores (op een schaal van 0-6) duiden op een verhoogd risico op zelfverwonding.",
    "designation" : [{
      "language" : "fr",
      "value" : "Severity of Self-harm Scale (sSOS)"
    },
    {
      "language" : "de",
      "value" : "Severity of Self-harm Scale (sSOS)"
    },
    {
      "language" : "en",
      "value" : "Severity of Self-harm Scale (sSOS)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "sSRMOOD",
    "display" : "Self-reported Mood Scale",
    "designation" : [{
      "language" : "fr",
      "value" : "Self-reported Mood Scale"
    },
    {
      "language" : "de",
      "value" : "Self-reported Mood Scale (sSRMOOD)"
    },
    {
      "language" : "en",
      "value" : "Self-reported Mood Scale (sSRMOOD)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "scale"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : false
    }]
  },
  {
    "code" : "cABUSE",
    "display" : "Mishandeling/Verwaarlozing",
    "designation" : [{
      "language" : "fr",
      "value" : "Maltraitance/Négligence"
    },
    {
      "language" : "de",
      "value" : "Missbrauch/Misshandlung"
    },
    {
      "language" : "en",
      "value" : "Abusive Relationship"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cACTIV",
    "display" : "Activiteiten",
    "designation" : [{
      "language" : "fr",
      "value" : "Activités"
    },
    {
      "language" : "de",
      "value" : "Soziale Teilhabe"
    },
    {
      "language" : "en",
      "value" : "Activities"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cADD",
    "display" : "Tabak- en alcoholgebruik",
    "designation" : [{
      "language" : "fr",
      "value" : "Usage de tabac et alcool"
    },
    {
      "language" : "de",
      "value" : "Tabak- und Alkoholkonsum"
    },
    {
      "language" : "en",
      "value" : "Tobacco and Alcohol Use (Smoking and Drinking) - SR"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cADL",
    "display" : "Activiteiten van het dagelijks leven (ADL)",
    "designation" : [{
      "language" : "fr",
      "value" : "Activités de la vie quotidienne (AVQ)"
    },
    {
      "language" : "de",
      "value" : "Elementare Aktivitäten des täglichen Lebens (ATL)"
    },
    {
      "language" : "en",
      "value" : "Activities of Daily Living"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cBEHAV",
    "display" : "Gedrag",
    "designation" : [{
      "language" : "fr",
      "value" : "Comportement"
    },
    {
      "language" : "de",
      "value" : "Verhalten"
    },
    {
      "language" : "en",
      "value" : "Behavior"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cBOWEL",
    "display" : "Darmproblemen",
    "designation" : [{
      "language" : "fr",
      "value" : "Problèmes intestinaux"
    },
    {
      "language" : "de",
      "value" : "Darmprobleme"
    },
    {
      "language" : "en",
      "value" : "Bowel Conditions"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cBRITSU",
    "display" : "Mantelzorg",
    "designation" : [{
      "language" : "fr",
      "value" : "Support informel"
    },
    {
      "language" : "de",
      "value" : "Informelle Unterstützung"
    },
    {
      "language" : "en",
      "value" : "Informal Support"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cCARDIO",
    "display" : "Hart en ademhaling",
    "designation" : [{
      "language" : "fr",
      "value" : "Problèmes cardio-respiratoires"
    },
    {
      "language" : "de",
      "value" : "Herz-Lungenerkrankungen"
    },
    {
      "language" : "en",
      "value" : "Cardiorespiratory Conditions"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cCOGNIT",
    "display" : "Cognitieverlies",
    "designation" : [{
      "language" : "fr",
      "value" : "Perte cognitive"
    },
    {
      "language" : "de",
      "value" : "Kognitive Fähigkeiten"
    },
    {
      "language" : "en",
      "value" : "Cognitive Loss"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cCOMMUN",
    "display" : "Communicatie",
    "designation" : [{
      "language" : "fr",
      "value" : "Communication"
    },
    {
      "language" : "de",
      "value" : "Kommunikation"
    },
    {
      "language" : "en",
      "value" : "Communication"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cDEHYD",
    "display" : "Dehydratatie",
    "designation" : [{
      "language" : "fr",
      "value" : "Déshydratation"
    },
    {
      "language" : "de",
      "value" : "Dehydratation"
    },
    {
      "language" : "en",
      "value" : "Dehydration"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cDELIR",
    "display" : "Delirium",
    "designation" : [{
      "language" : "fr",
      "value" : "Delirium"
    },
    {
      "language" : "de",
      "value" : "Delir"
    },
    {
      "language" : "en",
      "value" : "Delirium"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cDENTISTREFER",
    "display" : "Doorverwijzing naar de tandarts",
    "designation" : [{
      "language" : "fr",
      "value" : "Orientation vers un dentiste."
    },
    {
      "language" : "de",
      "value" : "überweisung an den Zahnarzt"
    },
    {
      "language" : "en",
      "value" : "CAP Referral to a dentist"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cDRUG",
    "display" : "Juist en verantwoord medicatiegebruik",
    "designation" : [{
      "language" : "fr",
      "value" : "Médicaments"
    },
    {
      "language" : "de",
      "value" : "Medikation"
    },
    {
      "language" : "en",
      "value" : "Appropriate Medications"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cENVIR",
    "display" : "Thuisomgeving",
    "designation" : [{
      "language" : "fr",
      "value" : "Optimalisation de l'environnement à domicile"
    },
    {
      "language" : "de",
      "value" : "Optimale Anpassung der häuslichen Umgebung"
    },
    {
      "language" : "en",
      "value" : "Home Environment Optimization"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cFALLS",
    "display" : "Valincidenten",
    "designation" : [{
      "language" : "fr",
      "value" : "Chutes"
    },
    {
      "language" : "de",
      "value" : "Stürze"
    },
    {
      "language" : "en",
      "value" : "Falls"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cFEEDTB",
    "display" : "Sondevoeding",
    "designation" : [{
      "language" : "fr",
      "value" : "Alimentation par sonde"
    },
    {
      "language" : "de",
      "value" : "Sondenernährung"
    },
    {
      "language" : "en",
      "value" : "Feeding Tube"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cHSBEHAV",
    "display" : "Gedrag - Ziekenhuis",
    "designation" : [{
      "language" : "fr",
      "value" : "Comportement - Hôpital"
    },
    {
      "language" : "de",
      "value" : "Verhalten - Krankenhaus"
    },
    {
      "language" : "en",
      "value" : "Behaviour - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cHSCOGNIT",
    "display" : "Cognitieverlies - Ziekenhuis",
    "designation" : [{
      "language" : "fr",
      "value" : "Perte cognitive - Hôpital"
    },
    {
      "language" : "de",
      "value" : "Kognitive Fähigkeiten - Krankenhaus"
    },
    {
      "language" : "en",
      "value" : "Cognitive - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cHSCOMMUN",
    "display" : "Communicatie - Ziekenhuis",
    "designation" : [{
      "language" : "fr",
      "value" : "Communication - Hôpital"
    },
    {
      "language" : "de",
      "value" : "Kommunikation - Krankenhaus"
    },
    {
      "language" : "en",
      "value" : "Communication - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cHSDEPRESS",
    "display" : "Depressie - Ziekenhuis",
    "designation" : [{
      "language" : "fr",
      "value" : "Dépression - Hôpital"
    },
    {
      "language" : "de",
      "value" : "Depression - Krankenhaus"
    },
    {
      "language" : "en",
      "value" : "Depression - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cHSFALLS",
    "display" : "Valincidenten - Ziekenhuis",
    "designation" : [{
      "language" : "fr",
      "value" : "Chutes - Hôpital"
    },
    {
      "language" : "de",
      "value" : "Stürze - Krankenhaus"
    },
    {
      "language" : "en",
      "value" : "Falls - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cHSINSTITUTION",
    "display" : "Kans op opname in een voorziening - Ziekenhuis",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque d'institutionnalisation - Hôpital"
    },
    {
      "language" : "de",
      "value" : "Risiko der Unterbringung in einer Langzeitpflegestruktur - Krankenhauss"
    },
    {
      "language" : "en",
      "value" : "Institutional Risk - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cHSPAIN",
    "display" : "Pijn - Ziekenhuis",
    "designation" : [{
      "language" : "fr",
      "value" : "Douleur - Hôpital"
    },
    {
      "language" : "de",
      "value" : "Schmerzen - Krankenhaus"
    },
    {
      "language" : "en",
      "value" : "Pain - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cHSREADMISSION",
    "display" : "Kans op heropname",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque de réhospitalisation"
    },
    {
      "language" : "de",
      "value" : "Risiko einer Wiederaufnahme"
    },
    {
      "language" : "en",
      "value" : "Readmission - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cHSUNDERNUTRITION",
    "display" : "Ondervoeding - Ziekenhuis",
    "designation" : [{
      "language" : "fr",
      "value" : "Malnutrition - Hôpital"
    },
    {
      "language" : "de",
      "value" : "Unterernährung - Krankenhaus"
    },
    {
      "language" : "en",
      "value" : "Undernutrition - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cIADL",
    "display" : "Instrumentele activiteiten van het dagelijks leven (IADL)",
    "designation" : [{
      "language" : "fr",
      "value" : "Activités instrumentales de la vie quotidienne (AIVQ)"
    },
    {
      "language" : "de",
      "value" : "Instrumentelle Aktivitäten des täglichen Lebens (IATL)"
    },
    {
      "language" : "en",
      "value" : "Instrumental Activities of Daily Living"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHCRIM",
    "display" : "Criminele activiteiten",
    "designation" : [{
      "language" : "fr",
      "value" : "Activité criminelle"
    },
    {
      "language" : "de",
      "value" : "Kriminelle Aktivitäten"
    },
    {
      "language" : "en",
      "value" : "Criminal Activity - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHCTRLINT",
    "display" : "Vrijheidsbeperkende maatregelen",
    "designation" : [{
      "language" : "fr",
      "value" : "Interventions axées sur le contrôle"
    },
    {
      "language" : "de",
      "value" : "Freiheitseinschränkende Maßnahmen"
    },
    {
      "language" : "en",
      "value" : "Control Interventions - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHEDEMP",
    "display" : "Opleiding en werk",
    "designation" : [{
      "language" : "fr",
      "value" : "Éducation et travail"
    },
    {
      "language" : "de",
      "value" : "Ausbildung und Arbeit"
    },
    {
      "language" : "en",
      "value" : "Education and Employment - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHEXER",
    "display" : "Beweging",
    "designation" : [{
      "language" : "fr",
      "value" : "Exercices physiques"
    },
    {
      "language" : "de",
      "value" : "Bewegung"
    },
    {
      "language" : "en",
      "value" : "Exercise - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHFINAN",
    "display" : "Persoonlijke financiën",
    "designation" : [{
      "language" : "fr",
      "value" : "Finances personnelles"
    },
    {
      "language" : "de",
      "value" : "Persönliche Finanzen"
    },
    {
      "language" : "en",
      "value" : "Personal Finances - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHHARMOTH",
    "display" : "Schade aan anderen",
    "designation" : [{
      "language" : "fr",
      "value" : "Tort infligé aux autres"
    },
    {
      "language" : "de",
      "value" : "Fremdbeschädigung"
    },
    {
      "language" : "en",
      "value" : "Harm to Others - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHINFSUPP",
    "display" : "Mantelzorg - Mentale gezondheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Soutien informel - Santé mentale"
    },
    {
      "language" : "de",
      "value" : "Informelle Unterstützung - Psychische Gesundheit"
    },
    {
      "language" : "en",
      "value" : "Informal Support - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHIPCON",
    "display" : "Intermenselijke conflicten",
    "designation" : [{
      "language" : "fr",
      "value" : "Conflit interpersonnel"
    },
    {
      "language" : "de",
      "value" : "Zwischenmenschliche Konflikte"
    },
    {
      "language" : "en",
      "value" : "Interpersonal Conflict - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHMEDMGT",
    "display" : "Geneesmiddelenbeheer en therapietrouw",
    "designation" : [{
      "language" : "fr",
      "value" : "Gestion de la pharmacothérapie et fidélité au traitement"
    },
    {
      "language" : "de",
      "value" : "Umgang mit Medikamenten und Compliance"
    },
    {
      "language" : "en",
      "value" : "Medication Management and Adherence - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHPAIN",
    "display" : "Pijn - Mentale gezondheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Douleur - Santé mentale"
    },
    {
      "language" : "de",
      "value" : "Schmerzen - Psychische Gesundheit"
    },
    {
      "language" : "en",
      "value" : "Pain - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHREHOSP",
    "display" : "Heropname",
    "designation" : [{
      "language" : "fr",
      "value" : "Réhospitalisation"
    },
    {
      "language" : "de",
      "value" : "Wiederaufnahme"
    },
    {
      "language" : "en",
      "value" : "Rehospitalization - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHSELFCR",
    "display" : "Zelfzorg",
    "designation" : [{
      "language" : "fr",
      "value" : "Autonomie"
    },
    {
      "language" : "de",
      "value" : "Selbstversorgung"
    },
    {
      "language" : "en",
      "value" : "Self-Care - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHSELFHA",
    "display" : "Zelfmoordgedrag en opzettelijke zelfverwonding",
    "designation" : [{
      "language" : "fr",
      "value" : "Suicidabilité et acte autodestructeur intentionnel"
    },
    {
      "language" : "de",
      "value" : "Suizidales Verhalten und vorsätzliche Selbstverletzung"
    },
    {
      "language" : "en",
      "value" : "Purposeful Self-Harm - ESP"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHSLEEP",
    "display" : "Slaapstoornissen - Mentale gezondheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Trouble du sommeil - Santé mentale"
    },
    {
      "language" : "de",
      "value" : "Schlafstörungen - Psychische Gesundheit"
    },
    {
      "language" : "en",
      "value" : "Sleep Disturbances - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHSMOKE",
    "display" : "Roken",
    "designation" : [{
      "language" : "fr",
      "value" : "Fumeur"
    },
    {
      "language" : "de",
      "value" : "Rauchen"
    },
    {
      "language" : "en",
      "value" : "Smoking - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHSOCREL",
    "display" : "Sociale relaties - Mentale gezondheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Relations sociales - Santé mentale"
    },
    {
      "language" : "de",
      "value" : "Soziale Beziehungen - Psychische Gesundheit"
    },
    {
      "language" : "en",
      "value" : "Social Relationships - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHSSDIS",
    "display" : "Ondersteuningskader bij ontslag",
    "designation" : [{
      "language" : "fr",
      "value" : "Systèmes de soutien après la sortie"
    },
    {
      "language" : "de",
      "value" : "Unterstützungskonzept bei der Entlassung"
    },
    {
      "language" : "en",
      "value" : "Support Systems for Discharge - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHSUBUSE",
    "display" : "Middelengebruik",
    "designation" : [{
      "language" : "fr",
      "value" : "Consommation de substances"
    },
    {
      "language" : "de",
      "value" : "Substanzgebrauch"
    },
    {
      "language" : "en",
      "value" : "Substance Use - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHTRAUMA",
    "display" : "Traumatische levensgebeurtenissen",
    "designation" : [{
      "language" : "fr",
      "value" : "Événements traumatisants de la vie"
    },
    {
      "language" : "de",
      "value" : "Traumatische Lebensereignisse"
    },
    {
      "language" : "en",
      "value" : "Traumatic Life Events - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMHWTMGT",
    "display" : "Gewichtsmanagement",
    "designation" : [{
      "language" : "fr",
      "value" : "Gestion du poids"
    },
    {
      "language" : "de",
      "value" : "Gewichtsmanagement"
    },
    {
      "language" : "en",
      "value" : "Weight Management - (C)MH"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cMOOD",
    "display" : "Stemming",
    "designation" : [{
      "language" : "fr",
      "value" : "Humeur"
    },
    {
      "language" : "de",
      "value" : "Stimmung"
    },
    {
      "language" : "en",
      "value" : "Mood"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cNUTR",
    "display" : "Ondervoeding",
    "designation" : [{
      "language" : "fr",
      "value" : "Malnutrition"
    },
    {
      "language" : "de",
      "value" : "Unterernährung"
    },
    {
      "language" : "en",
      "value" : "Nutrition - PC"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cORALHYG",
    "display" : "Mondhygiëne",
    "designation" : [{
      "language" : "fr",
      "value" : "Hygiène bucco-dentaire"
    },
    {
      "language" : "de",
      "value" : "Mund- und Zahnhygiene"
    },
    {
      "language" : "en",
      "value" : "CAP Oral hygiene"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cPACTIV",
    "display" : "Bevordering van de lichaamsbeweging",
    "designation" : [{
      "language" : "fr",
      "value" : "Promotion des activités physiques"
    },
    {
      "language" : "de",
      "value" : "Förderung der körperlichen Aktivität"
    },
    {
      "language" : "en",
      "value" : "Physical Activity Promotion"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cPAIN",
    "display" : "Pijn",
    "designation" : [{
      "language" : "fr",
      "value" : "Douleur"
    },
    {
      "language" : "de",
      "value" : "Schmerzen"
    },
    {
      "language" : "en",
      "value" : "Pain"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cPCDYS",
    "display" : "Dyspneu",
    "designation" : [{
      "language" : "fr",
      "value" : "Dyspnée"
    },
    {
      "language" : "de",
      "value" : "Dyspnoe"
    },
    {
      "language" : "en",
      "value" : "Dyspnea - PC"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cPCFATIG",
    "display" : "Vermoeidheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Fatigue"
    },
    {
      "language" : "de",
      "value" : "Ermüdung"
    },
    {
      "language" : "en",
      "value" : "Fatigue - PC"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cPCMOOD",
    "display" : "Stemming-Palliative Care",
    "designation" : [{
      "language" : "fr",
      "value" : "Humeur - Soins palliatifs"
    },
    {
      "language" : "de",
      "value" : "Stimmung - Palliativpflege"
    },
    {
      "language" : "en",
      "value" : "Mood - PC"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cPCNUTR",
    "display" : "Voeding - Palliatieve zorg",
    "designation" : [{
      "language" : "fr",
      "value" : "Alimentation - Soin palliatif"
    },
    {
      "language" : "de",
      "value" : "Ernährung - Palliativpflege"
    },
    {
      "language" : "en",
      "value" : "Nutrition - PC"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cPCPAIN",
    "display" : "Pijn - Palliatieve zorg",
    "designation" : [{
      "language" : "fr",
      "value" : "Douleur - Soin palliatif"
    },
    {
      "language" : "de",
      "value" : "Schmerzen - Palliativpflege"
    },
    {
      "language" : "en",
      "value" : "Pain - PC"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cPCSLEEP",
    "display" : "Slaapstoornis - Palliatieve zorg",
    "designation" : [{
      "language" : "fr",
      "value" : "Troubles du sommeil - Soin palliatif"
    },
    {
      "language" : "de",
      "value" : "Schlafstörungen - Palliativpflege"
    },
    {
      "language" : "en",
      "value" : "Sleep - PC"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cPULCER",
    "display" : "Decubitus",
    "designation" : [{
      "language" : "fr",
      "value" : "Ulcères de pression"
    },
    {
      "language" : "de",
      "value" : "Dekubitus"
    },
    {
      "language" : "en",
      "value" : "Pressure Ulcer"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cRESTR",
    "display" : "Fysieke fixatie",
    "designation" : [{
      "language" : "fr",
      "value" : "Contention physique"
    },
    {
      "language" : "de",
      "value" : "Freiheitseinschränkende Maßnahmen"
    },
    {
      "language" : "en",
      "value" : "Physical Restraint"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cRISK",
    "display" : "Kans op opname in een voorziening",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque d'institutionnalisation"
    },
    {
      "language" : "de",
      "value" : "Risiko der Unterbringung in einer Langzeitpflegestruktur"
    },
    {
      "language" : "en",
      "value" : "Institutional Risk"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cSOCFUNC",
    "display" : "Sociale omgang",
    "designation" : [{
      "language" : "fr",
      "value" : "Relations sociales"
    },
    {
      "language" : "de",
      "value" : "Soziales Netz"
    },
    {
      "language" : "en",
      "value" : "Social Relationships"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cURIN",
    "display" : "Urine-incontinentie",
    "designation" : [{
      "language" : "fr",
      "value" : "Incontinence urinaire"
    },
    {
      "language" : "de",
      "value" : "Urinkontinenz"
    },
    {
      "language" : "en",
      "value" : "Urinary Incontinence"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cpHSADL",
    "display" : "Activiteiten van het dagelijks leven (ADL)- Preventie",
    "designation" : [{
      "language" : "fr",
      "value" : "Activités de la vie quotidienne (AVQ)- Prévention"
    },
    {
      "language" : "de",
      "value" : "Elementare Aktivitäten des täglichen Lebens (ATL) - Prävention"
    },
    {
      "language" : "en",
      "value" : "ADL Prevention - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cpHSDELIRIUM",
    "display" : "Delirium - Preventie",
    "designation" : [{
      "language" : "fr",
      "value" : "Delirium - Prévention"
    },
    {
      "language" : "de",
      "value" : "Delir - Prävention"
    },
    {
      "language" : "en",
      "value" : "Delirium Prevention - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cpHSPULCER",
    "display" : "Decubitus - Ziekenhuis",
    "designation" : [{
      "language" : "fr",
      "value" : "Ulcères de pression - Hôpital"
    },
    {
      "language" : "de",
      "value" : "Dekubitus - Krankenhaus"
    },
    {
      "language" : "en",
      "value" : "Pressure Ulcer Prevention - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "cpcPUIMP",
    "display" : "Decubitus - Palliatieve zorg",
    "designation" : [{
      "language" : "fr",
      "value" : "Ulcères de pression - Soin palliatif"
    },
    {
      "language" : "de",
      "value" : "Dekubitus - Palliativpflege"
    },
    {
      "language" : "en",
      "value" : "Pressure Ulcer Improvement - PC"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "ctHSADL",
    "display" : "Activiteiten van het dagelijks leven (ADL)- Behandeling",
    "designation" : [{
      "language" : "fr",
      "value" : "Activités de la vie quotidienne (AVQ)- Traitement"
    },
    {
      "language" : "de",
      "value" : "Elementare Aktivitäten des täglichen Lebens (ATL) - Behandlung"
    },
    {
      "language" : "en",
      "value" : "ADL Treatment - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "ctHSDELIRIUM",
    "display" : "Delirium - Behandeling",
    "designation" : [{
      "language" : "fr",
      "value" : "Delirium - Traitement"
    },
    {
      "language" : "de",
      "value" : "Delir - Behandlung"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : false
    }]
  },
  {
    "code" : "ctHSPULCER",
    "display" : "Decubitus - Behandeling - Ziekenhuis",
    "designation" : [{
      "language" : "fr",
      "value" : "Ulcères de pression - Traitement - Hôpital"
    },
    {
      "language" : "de",
      "value" : "Dekubitus - Behandlung - Krankenhaus"
    },
    {
      "language" : "en",
      "value" : "Pressure Ulcer Treatment - HS"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "bisEPA",
    "display" : "Risico op een ernstige psychiatrische aandoening",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque d'un trouble psychiatrique grave"
    },
    {
      "language" : "de",
      "value" : "Risiko einer schweren psychischen Erkrankung"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "screener"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : false
    }]
  },
  {
    "code" : "bisPallzorg",
    "display" : "Aanwijzingen voor palliatieve zorgnoden’",
    "designation" : [{
      "language" : "fr",
      "value" : "Indications de besoins en soins palliatifs"
    },
    {
      "language" : "de",
      "value" : "Hinweis auf einen palliativen Versorgunsbedarf"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "screener"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : false
    }]
  },
  {
    "code" : "bisPict1",
    "display" : "PICT-1 of BelRAI Palliative Screener",
    "designation" : [{
      "language" : "fr",
      "value" : "PICT-1 ou BelRAI Palliative Screener"
    },
    {
      "language" : "de",
      "value" : "PICT-1 of BelRAI Palliative Screener"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "screener"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : false
    }]
  },
  {
    "code" : "section_02",
    "display" : "MODULE 1: IADL - Uitvoering en mogelijkheden",
    "designation" : [{
      "language" : "fr",
      "value" : "MODULE 1 : AIVQ - Performance et capacité"
    },
    {
      "language" : "de",
      "value" : "MODUL 1: IATL - Leistung und Fähigkeit"
    },
    {
      "language" : "en",
      "value" : "MODULE 1: IADL – Performance and capabilities"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "screener"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "section_03",
    "display" : "MODULE 2: ADL - Functioneren",
    "designation" : [{
      "language" : "fr",
      "value" : "MODULE 2 : AVQ - Performance"
    },
    {
      "language" : "de",
      "value" : "MODUL 2: ATL - Leistung"
    },
    {
      "language" : "en",
      "value" : "MODULE 2: ADL – Functioning"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "screener"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "section_04",
    "display" : "MODULE 3: Cognitieve problemen",
    "designation" : [{
      "language" : "fr",
      "value" : "MODULE 3 : Troubles cognitifs"
    },
    {
      "language" : "de",
      "value" : "MODULE 3: Kognition"
    },
    {
      "language" : "en",
      "value" : "MODULE 3: Cognitive problems"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "screener"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "section_05",
    "display" : "MODULE 4: Psychische problemen",
    "designation" : [{
      "language" : "fr",
      "value" : "MODULE 4 : Troubles psychiques"
    },
    {
      "language" : "de",
      "value" : "MODULE 4: Psychische Störungen"
    },
    {
      "language" : "en",
      "value" : "MODULE 4: Psychological problems"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "screener"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "section_06",
    "display" : "MODULE 5: Gedragsproblemen",
    "designation" : [{
      "language" : "fr",
      "value" : "MODULE 5 : Troubles du comportement"
    },
    {
      "language" : "de",
      "value" : "MODULE 5: Verhaltensstörungen"
    },
    {
      "language" : "en",
      "value" : "MODULE 5: Behavioural problems"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "screener"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "scr_fulleval",
    "display" : "Het is aan te raden dat voor deze persoon een volledige BelRAI-beoordeling wordt opgestart. Deze persoon heeft immers complexe problemen die best multidisciplinair worden aangepakt.",
    "designation" : [{
      "language" : "fr",
      "value" : "Il est conseillé de commencer une évaluation BelRAI complète pour la personne car la complexité des difficultés qu’elle présente doit être abordée par une équipe multidisciplinaire."
    },
    {
      "language" : "de",
      "value" : "Es ist ratsam, dass eine vollständige BelRAI-Bewertung für diese Person begonnen wird. Schließlich hat diese Person komplexe Probleme, die am besten multidisziplinär behandelt werden."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    }]
  },
  {
    "code" : "scr_no_fulleval",
    "display" : "Voor deze persoon hoeft u in principe op dit moment geen volledige BelRAI-beoordeling op te starten. Het staat u uiteraard vrij dat wel te doen op basis van uw eigen professioneel en klinisch oordeel of dat van uw collega’s.",
    "designation" : [{
      "language" : "fr",
      "value" : "Une évaluation complète n’est pas nécessaire. Cependant, vous pouvez toujours réaliser une évaluation sur base de votre jugement professionnel ou sur base du jugement de vos collègues."
    },
    {
      "language" : "de",
      "value" : "Für diese Person ist es im Prinzip nicht erforderlich, eine vollständige BelRAI-Bewertung durchzuführen. Natürlich können/dürfen Sie eine vollständige BelRAI-Bewertung beginnen auf der Grundlage Ihrer eigenen fachlichen und klinischen Beurteilung oder der Ihrer Kollegen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    }]
  },
  {
    "code" : "pscr_fulleval",
    "display" : "Als palliatieve patiënt geïdentificeerd. Vul een volledig BelRAI Palliative Care instrument in. Definieer, samen met de patiënt en in interdisciplinair overleg, een zorgplan en een vroegtijdige zorgplanning.",
    "designation" : [{
      "language" : "fr",
      "value" : "Identifié comme patient palliatif. Remplissez un instrument complet du BelRAI Soins palliatifs. Définissez un plan de soins et un advance care planning avec votre patient et en concertation interdisciplinaire."
    },
    {
      "language" : "de",
      "value" : "Als Palliativpatient identifiziert. Füllen Sie ein komplettes BelRAI Palliative Care Instrument aus. Definieren Sie gemeinsam mit Ihrem Patienten/Ihrer Patientin und in multidisziplinärer Absprache einen Pflegeplan und eine frühzeitige Pflegeplanung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "Palliative Screener"
    }]
  },
  {
    "code" : "pscr_no_fulleval",
    "display" : "Niet als palliatieve patiënt geïdentificeerd.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non identifié comme patient palliatif."
    },
    {
      "language" : "de",
      "value" : "Nicht als Palliativpatient identifiziert."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "Palliative Screener"
    }]
  },
  {
    "code" : "aHSDELIRIUM_0",
    "display" : "Negatief",
    "designation" : [{
      "language" : "fr",
      "value" : "Négatif"
    },
    {
      "language" : "de",
      "value" : "Negativ"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aHSDELIRIUM"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "aHSDELIRIUM_1",
    "display" : "Positief",
    "designation" : [{
      "language" : "fr",
      "value" : "Positif"
    },
    {
      "language" : "de",
      "value" : "Positiv"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aHSDELIRIUM"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "aHSDEMENTIA_0",
    "display" : "Negatief",
    "designation" : [{
      "language" : "fr",
      "value" : "Négatif"
    },
    {
      "language" : "de",
      "value" : "Negativ"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aHSDEMENTIA"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "aHSDEMENTIA_1",
    "display" : "Positief",
    "designation" : [{
      "language" : "fr",
      "value" : "Positif"
    },
    {
      "language" : "de",
      "value" : "Positiv"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aHSDEMENTIA"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "aHSDEPRESSION_0",
    "display" : "Negatief",
    "designation" : [{
      "language" : "fr",
      "value" : "Négatif"
    },
    {
      "language" : "de",
      "value" : "Negativ"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aHSDEPRESSION"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "aHSDEPRESSION_1",
    "display" : "Positief",
    "designation" : [{
      "language" : "fr",
      "value" : "Positif"
    },
    {
      "language" : "de",
      "value" : "Positiv"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aHSDEPRESSION"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "aHSNUTRITION_0",
    "display" : "Negatief",
    "designation" : [{
      "language" : "fr",
      "value" : "Négatif"
    },
    {
      "language" : "de",
      "value" : "Negativ"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aHSNUTRITION"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "aHSNUTRITION_1",
    "display" : "Positief",
    "designation" : [{
      "language" : "fr",
      "value" : "Positif"
    },
    {
      "language" : "de",
      "value" : "Positiv"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aHSNUTRITION"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "aMAPLE_1",
    "display" : "Lage prioriteit",
    "designation" : [{
      "language" : "fr",
      "value" : "Priorité basse"
    },
    {
      "language" : "de",
      "value" : "Geringe Priorität"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aMAPLE"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "aMAPLE_2",
    "display" : "Milde prioriteit",
    "designation" : [{
      "language" : "fr",
      "value" : "Priorité faible"
    },
    {
      "language" : "de",
      "value" : "Leichte Priorität"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aMAPLE"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "aMAPLE_3",
    "display" : "Matige prioriteit",
    "designation" : [{
      "language" : "fr",
      "value" : "Priorité modérée"
    },
    {
      "language" : "de",
      "value" : "Moderate Priorität"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aMAPLE"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "aMAPLE_4",
    "display" : "Hoge prioriteit",
    "designation" : [{
      "language" : "fr",
      "value" : "Haute priorité"
    },
    {
      "language" : "de",
      "value" : "Hohe Priorität"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aMAPLE"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "aMAPLE_5",
    "display" : "Zeer hoge prioriteit",
    "designation" : [{
      "language" : "fr",
      "value" : "Très haute priorité"
    },
    {
      "language" : "de",
      "value" : "Sehr hohe Priorität"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "aMAPLE"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "scr_BIS_EPA_1",
    "display" : "Resultaat submodule ‘Risico op een EPA’: Risico op een ernstige psychiatrische aandoening is onwaarschijnlijk. Invulling van het BelRAI Community Mental Health instrument is niet aan te raden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘Risque d’un TPS’ : Le risque d'un trouble psychiatrique grave est peu probable. Il n'est pas recommandé d'utiliser l'instrument BelRAI Community Mental Health."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚Risiko für eine schwere psychische Erkrankung‘: Das Risiko einer schweren psychischen Erkrankung ist wenig wahrscheinlich. Es wird nicht empfohlen, das BelRAI Community Mental Health Instrument zu verwenden."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisEPA"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "scr_BIS_EPA_2",
    "display" : "Resultaat submodule ‘Risico op een EPA’: Risico op een ernstige psychiatrische aandoening is aanwezig. Invulling van het BelRAI Community Mental Health instrument is te overwegen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘Risque d’un TPS’ : Le risque d’un trouble psychiatrique grave est présent. La mise en œuvre de l'instrument BelRAI Community Mental Health est à envisager."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚Risiko für eine schwere psychische Erkrankung‘: Das Risiko einer schweren psychischen Erkrankung ist vorhanden. Der Einsatz des BelRAI Community Mental Health Instruments ist in Erwägung zu ziehen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisEPA"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "scr_BIS_EPA_3",
    "display" : "Resultaat submodule ‘Risico op een EPA’: Risico op een ernstige psychiatrische aandoening is waarschijnlijk. Invulling van het BelRAI Community Mental Health instrument is sterk aan te raden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘Risque d’un TPS’ : Le risque d’un trouble psychiatrique est probable. l'instrument BelRAI Community Mental Health est fortement recommandé."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚Risiko für eine schwere psychische Erkrankung‘: Das Risiko einer schweren psychischen Erkrankung ist wahrscheinlich. Der Einsatz des BelRAI Community Mental Health Instruments wird nachdrücklich empfohlen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisEPA"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "scr_BIS_EPA_NA",
    "display" : "Resultaat submodule ‘Risico op een EPA’: Risico op een ernstige psychiatrische aandoening kan niet ingeschat worden omdat (een deel van) de items uit deze submodule niet werden ingevuld.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘Risque d’un TPS’ : Le risque de trouble psychiatrique grave ne peut pas être estimé car (une partie des) items de ce sous-module n'ont pas été complétés."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚Risiko für eine schwere psychische Erkrankung‘ : Das Risiko für eine schwere psychische Erkrankung kann nicht eingeschätzt werden, da (ein Teil der) Items dieses Submoduls nicht ausgefüllt wurden."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisEPA"
    }]
  },
  {
    "code" : "scr_BIS_EPA_NO",
    "display" : "Resultaat submodule ‘Risico op een EPA’: Deze submodule diende niet ingevuld te worden aangezien bij de openingsvragen van de module ‘psychische kwetsbaarheid’ werd aangegeven dat er geen psychische problematiek of psychiatrische aandoening gekend is bij het begeleidende/behandelende team en er geen bezorgdheid is over een mogelijke psychische kwetsbaarheid bij deze persoon.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘Risque d’un TPS’: Ce sous-module ne devait pas être complété car les questions d’ouverture du module ‘vulnérabilité psychique’ ont indiqué qu’aucun problème psychique ou trouble psychiatrique n’est connu par l’équipe d'accompagnement et/ou de soins. Il n’existe aucune inquiétude quant à une éventuelle vulnérabilité psychique chez cette personne."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚Risiko für eine schwere psychische Erkrankung‘: Dieses Submodul musste nicht ausgefüllt werden, da bei den Eingangsfragen des Moduls ‚Psychische Verletzlichkeit‘ angegeben wurde, dass beim begleitenden/behandelnden Team keine psychischen Problematiken oder psychiatrischen Erkrankungen bekannt sind und keine Besorgnis über eine mögliche psychische Verletzlichkeit bei dieser Person besteht."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisEPA"
    }]
  },
  {
    "code" : "scr_BIS_pallzorg_1",
    "display" : "Resultaat submodule ‘Aanwijzingen van palliatieve zorgnoden’: Er zijn geen aanwijzingen van palliatieve zorgnoden. Invulling van het BelRAI Palliative Care instrument is niet aan te raden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘Indications des besoins en soins palliatifs’: Il n'y a aucune indication de besoins en soins palliatifs. Il n'est pas recommandé d'utiliser l'instrument BelRAI Palliative Care."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚Hinweise zu palliativem Versorgungsbedarf‘: Es gibt keinen Hinweis auf einen palliativen Versorgunsbedarf. Die Verwendung des BelRAI Palliative Care Instruments wird nicht empfohlen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPallzorg"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "scr_BIS_pallzorg_2",
    "display" : "Resultaat submodule ‘Aanwijzingen van palliatieve zorgnoden’: Er zijn aanwijzingen van palliatieve zorgnoden. Vul submodule 2 ‘PICT-1 of BelRAI Palliative Screener (m.u.v. surprise question)' in.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘Indications des besoins en soins palliatifs’: Il y a des indications de besoins en soins palliatifs. Remplissez le sous-module 2 ‘PICT-1 ou BelRAI Palliative Screener (à l'exception de la question surprise)’."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚Hinweise zu palliativem Versorgungsbedarf‘: Es liegen Hinweise auf einen palliativen Versorgungsbedarf vor. Füllen Sie das Untermodul 2 ‚PICT-1 oder BelRAI Palliative Screener (mit Ausnahme der Surprise Question)‘ aus."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPallzorg"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "scr_BIS_pallzorg_3",
    "display" : "Resultaat submodule ‘Aanwijzingen van palliatieve zorgnoden’: Er zijn aanwijzingen van palliatieve zorgnoden. Vul submodule 2 ‘PICT-1 of BelRAI Palliative Screener (m.u.v. surprise question)‘ in. Invulling van het BelRAI Palliative Care instrument is aan te raden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘Indications des besoins en soins palliatifs’: Il y a des indications de besoins en soins palliatifs. Remplissez le sous-module 2 ‘PICT-1 ou BelRAI Palliative Screener (à l'exception de la question surprise)’. Il est recommandé d'utiliser l' instrument BelRAI Palliative Care."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚Hinweise zu palliativem Versorgungsbedarf‘: Es liegen Hinweise auf einen palliativen Versorgungsbedarf vor. Füllen Sie das Untermodul 2 ‘PICT-1 oder BelRAI Palliative Screener (mit Ausnahme der Surprise Question)’ aus. Die Verwendung des BelRAI Palliative Care Instruments wird empfohlen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPallzorg"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "scr_BIS_pallzorg_4",
    "display" : "Resultaat submodule ‘Aanwijzingen van palliatieve zorgnoden’: Er zijn aanwijzingen van palliatieve zorgnoden. Vul submodule 2 ‘PICT-1 of BelRAI Palliative Screener (m.u.v. surprise question)’ in. Invulling van het BelRAI Palliative Care instrument is aan te raden. Een gesprek rond vroegtijdige zorgplanning is aan te raden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘Indications des besoins en soins palliatifs’: Il y a des indications de besoins en soins palliatifs. Remplissez le sous-module 2 ‘PICT-1 ou BelRAI Palliative Screener (à l'exception de la question surprise)’. Il est recommandé d'utiliser l' instrument BelRAI Palliative Care et d’avoir un entretien à propos des directives anticipées."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚Hinweise zu palliativem Versorgungsbedarf‘: Es liegen Hinweise auf einen palliativen Versorgungsbedarf vor. Füllen Sie das Untermodul 2 ‘PICT-1 oder BelRAI Palliative Screener (mit Ausnahme der Surprise Question)’ aus. Die Anwendung des BelRAI Palliative Care Instruments wird empfohlen. Ein Gespräch über frühzeitige Versorgungsplanung ist ebenfalls anzuraten."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPallzorg"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "scr_BIS_pallzorg_5",
    "display" : "Resultaat submodule ‘Aanwijzingen van palliatieve zorgnoden’: Er zijn aanwijzingen van palliatieve zorgnoden. Vul submodule 2 ‘PICT-1 of BelRAI Palliative Screener (m.u.v. surprise question)’ in. Invulling van het BelRAI Palliative Care instrument is sterk aan te raden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘Indications des besoins en soins palliatifs’: Il y a des indications de besoins en soins palliatifs. Remplissez le sous-module 2 ‘PICT-1 ou BelRAI Palliative Screener (à l'exception de la question surprise)’. L'utilisation de l' instrument BelRAI Palliative Care est fortement recommandée."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚Hinweise zu palliativem Versorgungsbedarf‘: Es liegen Hinweise auf einen palliativen Versorgungsbedarf vor. Füllen Sie das Untermodul 2 ‘PICT-1 oder BelRAI Palliative Screener (mit Ausnahme der Surprise Question)’ aus. Die Anwendung des BelRAI Palliative Care Instruments wird nachdrücklich empfohlen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPallzorg"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "scr_BIS_pallzorg_6",
    "display" : "Resultaat submodule ‘Aanwijzingen van palliatieve zorgnoden’: Er zijn aanwijzingen van palliatieve zorgnoden. Vul submodule 2 ‘PICT-1 of BelRAI Palliative Screener (m.u.v. surprise question)’in. Invulling van het BelRAI Palliative Care instrument is sterk aan te raden. Een gesprek rond vroegtijdige zorgplanning is sterk aan te raden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘Indications des besoins en soins palliatifs’: Il y a des indications de besoins en soins palliatifs. Remplissez le sous-module 2 ‘PICT-1 ou BelRAI Palliative Screener (à l'exception de la question surprise)’. L'utilisation de l' instrument BelRAI Palliative Care est fortement recommandée. Un entretien à propos des directives anticipées est fortement recommandé."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚Hinweise zu palliativem Versorgungsbedarf‘: Es liegen Hinweise auf einen palliativen Versorgungsbedarf vor. Füllen Sie das Untermodul 2 ‘PICT-1 oder BelRAI Palliative Screener (mit Ausnahme der Surprise Question)’ aus. Die Anwendung des BelRAI Palliative Care Instruments wird nachdrücklich empfohlen. Ein Gespräch über eine frühzeitige Versorgungsplanung wird ebenfalls nachdrücklich empfohlen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPallzorg"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "scr_BIS_PICT1_1",
    "display" : "Resultaat submodule ‘PICT-1 of BelRAI Palliative Screener (m.u.v. surprise question)’: Er zijn aanwijzingen van palliatieve zorgnoden maar de persoon blijkt niet palliatief te zijn. Invulling van het BelRAI Palliative Care instrument is aan te raden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘PICT-1 ou BelRAI Palliative Screener (à l’exception de la question surprise)’: Il y a des indications de besoins en soins palliatifs, mais il ne semble pas y avoir de suivi en soins palliatifs organisé pour la personne. Il est recommandé d'utiliser l' instrument BelRAI Palliative Care."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚PICT-1 oder BelRAI Palliative Screener (außer Surprise Question)‘: Es liegen Hinweise auf einen palliativen Versorgungsbedarf vor, jedoch gilt die Person nicht als palliativ. Die Anwendung des BelRAI Palliative Care Instruments wird empfohlen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPict1"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "scr_BIS_PICT1_2",
    "display" : "Resultaat submodule ‘PICT-1 of BelRAI Palliative Screener (m.u.v. surprise question)’: Er zijn aanwijzingen van palliatieve zorgnoden maar de persoon blijkt niet palliatief te zijn. Invulling van het BelRAI Palliative Care instrument is aan te raden. Een gesprek rond vroegtijdige zorgplanning is aan te raden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘PICT-1 ou BelRAI Palliative Screener (à l’exception de la question surprise)’: Il y a des indications de besoins en soins palliatifs, mais il ne semble pas y avoir de suivi en soins palliatifs organisé pour la personne. Il est recommandé d'utiliser l' instrument BelRAI Palliative Care et d’avoir un entretien à propos des directives anticipées."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚PICT-1 oder BelRAI Palliative Screener (außer Surprise Question)‘: Es liegen Hinweise auf einen palliativen Versorgungsbedarf vor, doch die Person gilt nicht als palliativ. Die Anwendung des BelRAI Palliative Care Instruments wird empfohlen. Ein Gespräch über frühzeitige Versorgungsplanung wird ebenfalls empfohlen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPict1"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "scr_BIS_PICT1_3",
    "display" : "Resultaat submodule ‘PICT-1 of BelRAI Palliative Screener (m.u.v. surprise question)’: Persoon is palliatief. Invulling van het BelRAI Palliative Care instrument is sterk aan te raden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘PICT-1 ou BelRAI Palliative Screener (à l’exception de la question surprise)’: Des suivis en soins palliatifs sont organisés pour la personne. L'utilisation de l' instrument BelRAI Palliative Care est fortement recommandée."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚PICT-1 oder BelRAI Palliative Screener (außer Surprise Question)‘: Die Person ist palliativ. Die Anwendung des BelRAI Palliative Care Instruments wird nachdrücklich empfohlen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPict1"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "scr_BIS_PICT1_4",
    "display" : "Resultaat submodule ‘PICT-1 of BelRAI Palliative Screener (m.u.v. surprise question)’: Persoon is palliatief. Invulling van het BelRAI Palliative Care instrument is sterk aan te raden. Een gesprek rond vroegtijdige zorgplanning is sterk aan te raden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘PICT-1 ou BelRAI Palliative Screener (à l’exception de la question surprise)’: Des suivis en soins palliatifs sont organisés pour la personne. L'utilisation de l' instrument BelRAI Palliative Care est fortement recommandée. Un entretien à propos des directives anticipées est fortement recommandé."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚PICT-1 oder BelRAI Palliative Screener (außer Surprise Question)‘: Die Person ist palliativ. Die Anwendung des BelRAI Palliative Care Instruments wird nachdrücklich empfohlen. Ein Gespräch über frühzeitige Versorgungsplanung wird ebenfalls nachdrücklich empfohlen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPict1"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "scr_BIS_PICT1_NA",
    "display" : "Resultaat submodule ‘PICT-1 of BelRAI Palliative Screener (m.u.v. surprise question)’: Of de persoon palliatief is en invulling van het BelRAI Palliative Care instrument aan te raden is, kan niet ingeschat worden omdat (een deel van) de items uit deze submodule niet werden ingevuld.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘PICT-1 ou BelRAI Palliative Screener (à l’exception de la question surprise)’: Il n’est pas possible d’évaluer si la personne relève de soins palliatifs et s’il est recommandé ou non de compléter l’instrument BelRAI Soins palliatifs, car (une partie) des éléments de ce sous-module n’ont pas été complétés."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚PICT-1 oder BelRAI Palliative Screener (außer Surprise Question)‘: Ob die Person palliativ ist und das Ausfüllen des BelRAI Palliative Care Instruments empfehlenswert ist, kann nicht eingeschätzt werden, da (ein Teil der) Items dieses Submoduls nicht ausgefüllt wurden."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPict1"
    }]
  },
  {
    "code" : "scr_BIS_PICT1_NO",
    "display" : "Resultaat submodule ‘PICT-1 of BelRAI Palliative Screener (m.u.v. surprise question)’: Deze submodule diende niet ingevuld te worden aangezien uit de voorgaande submodule ‘Aanwijzingen van palliatieve zorgnoden’ bleek dat dergelijke aanwijzingen niet aanwezig zijn.",
    "designation" : [{
      "language" : "fr",
      "value" : "Résultat du sous-module ‘PICT-1 ou BelRAI Palliative Screener (à l’exception de la question surprise)’: Ce sous-module ne devait pas être complété car le sous-module précédent ‘Indications de besoins en soins palliatifs’ a montré que de telles indications ne sont pas présentes."
    },
    {
      "language" : "de",
      "value" : "Ergebnis des Submoduls ‚PICT-1 oder BelRAI Palliative Screener (außer Surprise Question)‘: Dieses Submodul musste nicht ausgefüllt werden, da aus dem vorhergehenden Submodul ‚Hinweise zu palliativem Versorgungsbedarf‘ hervorging, dass derartige Hinweise nicht vorhanden sind."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "bisPict1"
    }]
  },
  {
    "code" : "cABUSE_0",
    "display" : "Niet geactiveerd: geen directe indicatoren van mishandeling en stressveroorzakende factoren aanwezig.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : pas d'indicateurs directs de maltraitance et de présence de facteurs de stress."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine direkten Indikatoren von Misshandlungen und Stressfaktoren."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cABUSE"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cABUSE_1",
    "display" : "Geactiveerd wegens matig risico: alleen directe indicatoren van mishandeling.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque modéré : uniquement indicateurs direct de maltraitance."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: wegen mittlerem Risiko von direkten Indikatoren für Misshandlungen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cABUSE"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cABUSE_2",
    "display" : "Geactiveerd wegens hoogste risico: directe indicatoren van mishandeling en stressveroorzakende factoren aanwezig (in laatste dertig dagen).",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison du risque le plus élevé : indicateurs directs de maltraitance et de présence de facteurs de stress (dans les trente derniers jours)."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: wegen sehr hohem Risiko von direkten Indikatoren für Misshandlungen und Stressfaktoren (innerhalb der letzten 30 Tage)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cABUSE"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cACTIV_0",
    "display" : "Niet geactiveerd: sociaal actief en betrokken of niet in staat om aan dagelijkse besluitvorming te doen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : socialement actif et impliqué ou incapable de prendre des décisions quotidiennes."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: sozialaktiv und in alltägliche Entscheidungen eingebunden bzw. nicht in der Lage diese zu treffen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cACTIV"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cACTIV_1",
    "display" : "Geactiveerd wegens meestal niet betrokken bij sociale of andere activiteiten niettegenstaande enige cognitieve reserve om aan dagelijkse besluitvorming te doen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : ne participe généralement pas à des activités sociales ou autres malgré la capacité cognitive pour prendre des décisions quotidiennes."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: nicht sozialaktiv und aufgrund von kognitiven Einschränkungen nicht in alltägliche Entscheidungen eingebunden."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cACTIV"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cADD_0",
    "display" : "Niet geactiveerd: geen aanleiding tot stoppen met roken of reduceren van alcoholgebruik.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : aucune raison d'arrêter de fumer ou de réduire la consommation d'alcool."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: kein Grund das Rauchen zu beenden oder den Alkoholkonsum zu reduzieren."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cADD"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cADD_1",
    "display" : "Geactiveerd wegens dagelijks roken en/of alcoholbehoefte.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : fume et consomme de l'alcool quotidiennement."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: raucht und trinkt regelmäßig Alkohol."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cADD"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cADL_0",
    "display" : "Niet geactiveerd: het herstellen of het behouden van de functionele status om een ADL-terugval te voorkomen is geen prioriteit.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : le rétablissement ou le maintien du statut fonctionnel n’est pas une priorité pour prévenir une rechute dans les AVQ."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: Es ist nicht prioritär; die Funktionen wiederherzustellen oder zu erhalten um einen Rückfall vorzubeugen (insbesondere in Bezug auf die ADLs)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cADL"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cADL_1",
    "display" : "Geactiveerd om achteruitgang te voorkomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour prévenir un déclin."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um einen Rückfall vorzubeugen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cADL"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cADL_2",
    "display" : "Geactiveerd op de mogelijkheid tot verbetering.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : possibilité d'amélioration."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: Möglichkeit der Verbesserung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cADL"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cBEHAV_0",
    "display" : "Niet geactiveerd: geen gedragsproblemen (op gebied van ronddwalen, verbaal en fysiek geweld, sociaal storend gedrag, ongepast seksueel gedrag en weigeren van zorg) tijdens de laatste drie dagen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : pas de problème de comportement durant les 3 derniers jours (déambulation, violence verbale et physique, comportement sociale inapproprié, comportement sexuel inapproprié et résistance aux soins)."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine Verhaltensauffälligkeiten innerhalb der letzten drei Tage (verbale, physische Aggressionen, sozialunangepasstes Verhalten, sexuell unangepasstes Verhalten, Pflegeverweigerung)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cBEHAV"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cBEHAV_1",
    "display" : "Geactiveerd om te voorkomen dat gedragsproblemen (op gebied van ronddwalen, verbaal en fysiek geweld, sociaal storend gedrag, ongepast seksueel gedrag en weigeren van zorg) dagelijks gaan optreden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour prévenir chaque jour des problèmes de comportement (déambulation, violence verbale et physique, comportement sociale inapproprié, comportement sexuel inapproprié et résistance aux soins)."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: vermeiden von täglich auftretenden Verhaltensauffälligkeiten (verbale, physische Aggressionen, sozialunangepasstes Verhalten, sexuell unangepasstes Verhalten, Pflegeverweigerung)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cBEHAV"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cBEHAV_2",
    "display" : "Geactiveerd om dagelijkse gedragsproblemen (op gebied van ronddwalen, verbaal en fysiek geweld, sociaal storend gedrag, ongepast seksueel gedrag en weigeren van zorg te reduceren.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour réduire des problèmes quotidiens de comportement (déambulation, violence verbale et physique, comportement sociale inapproprié, comportement sexuel inapproprié et résistance aux soins)."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: Reduzierung von alltäglich auftretenden Verhaltensauffälligkeiten (verbale, physische Aggressionen, sozialunangepasstes Verhalten, sexuell unangepasstes Verhalten, Pflegeverweigerung)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cBEHAV"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cBOWEL_0",
    "display" : "Niet geactiveerd: eventueel behandelde darmproblemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : traitement éventuel des problèmes d'intestin."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: mögliche Behandlung eines Darmproblems."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cBOWEL"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cBOWEL_1",
    "display" : "Geactiveerd om achteruitgang te voorkomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour la prévention du déclin."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um einen Rückfall vorzubeugen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cBOWEL"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cBOWEL_2",
    "display" : "Geactiveerd op potentiële vooruitgang.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour un potentiel déclin."
    },
    {
      "language" : "de",
      "value" : "Aktiviert zur Vorbeugung eines Rückfalls."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cBOWEL"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cBRITSU_0",
    "display" : "Niet geactiveerd: afhankelijk op minstens één IADL-gebied gecombineerd met een ‘breekbaar’ informeel hulpverleningssysteem is niet van toepassing.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : dépendance pour au moins un domaine-AIVQ combiné avec un système d’assistance informel « fragile » n’est pas d’application."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: Abhängigkeit in mindestens einem IADL-Bereich kombiniert mit einem ‘fragilen’ informellen Betreuungssystem ist nicht anwendbar."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cBRITSU"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cBRITSU_1",
    "display" : "Geactiveerd wegens het afhankelijk zijn op minstens één IADL-gebied gecombineerd met een ‘breekbaar’ informeel hulpverleningssysteem.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un dépendance pour un domaine-AIVQ combiné avec un problème du système d'assistance informel."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: Abhängigkeit in einem IADL-Bereich kombiniert mit einem Problem der informellen Betreuungssystem."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cBRITSU"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cCARDIO_0",
    "display" : "Niet geactiveerd: er komen geen cardiorespiratoire symptomen voor.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : aucun symptôme cardio-respiratoire."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine kardio-pulmonalen Symptome."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cCARDIO"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cCARDIO_1",
    "display" : "Geactiveerd wegens één of meerdere cardiorespiratoire symptomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de la présence d'un ou plusieurs symptômes cardio-respiratoires."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund einem oder von mehreren kardio-pulmonalen Symptomen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cCARDIO"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cCOGNIT_0",
    "display" : "Niet geactiveerd.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cCOGNIT"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cCOGNIT_1",
    "display" : "Geactiveerd om het risico op cognitieve achteruitgang te controleren/op te volgen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour suivre/contrôler le risque le déclin cognitif."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um das Risiko eines kognitiven Rückfalls zu begleiten oder zu kontrollieren."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cCOGNIT"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cCOGNIT_2",
    "display" : "Geactiveerd om achteruitgang te voorkomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour prévenir le déclin."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um das Risiko eines Rückfalls vorzubeugen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cCOGNIT"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cCOMMUN_0",
    "display" : "Niet geactiveerd: functioneel herstel ter preventie van achteruitgang is klinisch gezien geen geschikt zorgdoel.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : récupération fonctionnelle pour prévenir le déclin n'est pas d'un point de vue clinique un objectif de soins approprié."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: Die Wiederherstellung oder der Erhalt der Funktionen zur Vorbeugung eines Rückfalls ist kein angepasstes Pflegeziel."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cCOMMUN"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cCOMMUN_1",
    "display" : "Geactiveerd op potentiële vooruitgang.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : potentiel d'amélioration."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: Möglichkeit der Verbesserung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cCOMMUN"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cCOMMUN_2",
    "display" : "Geactiveerd om achteruitgang te voorkomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour prévenir le déclin."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um einen Rückfall vorzubeugen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cCOMMUN"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cDEHYD_0",
    "display" : "Niet geactiveerd: geen verstoorde vochtbalans en/of dehydratatie.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : pas d'équilibre des fluides altéré et/ou de déshydratation."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: kein beeinträchtigter Flüssigkeitshaushalt und oder Dehydratation."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cDEHYD"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cDEHYD_1",
    "display" : "Geactiveerd wegens laag niveau: geen complicaties van dehydratatie.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un niveau faible : pas de complications de déshydratation."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von leichtem Risiko: keine Probleme mit Dehydratation."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cDEHYD"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cDEHYD_2",
    "display" : "Geactiveerd wegens hoog niveau: met oorzaken of complicaties van dehydratatie.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un niveau élevé : complications de déshydratation."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von hohem Risiko: Komplikationen mit Dehydratation."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cDEHYD"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cDELIR_0",
    "display" : "Niet geactiveerd: geen actieve deliriumsymptomen aanwezig.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : pas de symptôme de délire actif."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine aktiven Deliriumsymptome."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cDELIR"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cDELIR_1",
    "display" : "Geactiveerd wegens actieve deliriumsymptomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de symptômes de délire."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von Deliriumsymptomen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cDELIR"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cDENTISTREFER_0",
    "display" : "Niet geactiveerd, doorverwijzing naar een tandarts is momenteel geen prioriteit.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé, la consultation d'un dentiste n'est pas une priorité actuellement."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert,der Besuch eines Zahnarztes hat deerzeit keine Priorität"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cDENTISTREFER"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cDENTISTREFER_1",
    "display" : "Geactiveerd, doorverwijzing naar een tandarts is aangewezen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé, la consultation d'un dentiste est conseillée"
    },
    {
      "language" : "de",
      "value" : "Aktiviert, Zahnarztbesuch wird empfohlen"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cDENTISTREFER"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cDRUG_0",
    "display" : "Niet geactiveerd: medicatiereview is op dit moment geen prioriteit.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : la révision des médicaments n'est pas une priorité pour le moment."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: die Überprüfung der Medikation hat im Moment keine Priorität."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cDRUG"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cDRUG_1",
    "display" : "Geactiveerd wegens hoge prioriteit: meer dan negen verschillende geneesmiddelen gecombineerd met een onstabiele gezondheid.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'une priorité élevée : combinaison de plus de neuf médicaments différents avec une santé instable."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von hohem Risiko: Kombination von mehr als neun verschiedenen Medikamenten mit einem instabilen Gesundheitszustand."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cDRUG"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cENVIR_0",
    "display" : "Niet geactiveerd: geen combinatie van een zwakke fysieke of mentale toestand met een problematische woonomgeving.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : pas de combinaison d'une situation physique ou mentale précaire avec un environnement problématique."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine Kombination einer physischen oder mentalen Situation mit einer problematischen Wohnumgebung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cENVIR"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cENVIR_1",
    "display" : "Geactiveerd wegens een zwakke fysieke of mentale toestand gecombineerd met een problematische woonomgeving.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'une combinaison d'une situation physique ou mentale précaire avec un environnement problématique."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: Kombination einer physischen oder mentalen Situation mit einer problematischen Wohnumgebung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cENVIR"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cFALLS_0",
    "display" : "Niet geactiveerd: geen valincidenten in de laatste 90 dagen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : pas de chute dans les 90 derniers jours."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: kein Sturz in den letzten 90 Tagen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cFALLS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cFALLS_1",
    "display" : "Geactiveerd wegens een gemiddeld risico op valincidenten, gebaseerd op één gerapporteerd valincident in de laatste 90 dagen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour cause d'un risque moyen de chutes, basé sur un incident de chute rapporté dans les 90 derniers jours."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: mittleres Sturzrisiko, aufgrund eines Sturzes innerhalb der letzten 90 Tage."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cFALLS"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cFALLS_2",
    "display" : "Geactiveerd wegens een hoog risico op valincidenten, gebaseerd op veel gerapporteerde valincidenten in de laatste 30 dagen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque élevé de chutes, basé sur beaucoup de chutes rapportées dans les 30 derniers jours."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: hohes Sturzrisiko, aufgrund mehrerer Stürze innerhalb der letzten 30 Tage."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cFALLS"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cFEEDTB_0",
    "display" : "Niet geactiveerd.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cFEEDTB"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cFEEDTB_1",
    "display" : "Geactiveerd wegens laag risico: de persoon heeft geen cognitieve capaciteiten meer.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un faible risque : la personne n'a plus de capacités cognitives."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von leichtem Risiko: die Person hat keine kognitiven Fähigkeiten mehr."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cFEEDTB"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cFEEDTB_2",
    "display" : "Geactiveerd wegens hoog risico: de persoon heeft nog enkele cognitieve capaciteiten.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque élevé : la personne a encore quelques capacités cognitives."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von hohem Risiko: die Person hat noch einige kognitive Fähigkeiten."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cFEEDTB"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cHSBEHAV_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSBEHAV"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cHSBEHAV_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSBEHAV"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cHSCOGNIT_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSCOGNIT"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cHSCOGNIT_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSCOGNIT"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cHSCOMMUN_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSCOMMUN"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cHSCOMMUN_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSCOMMUN"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cHSDEPRESS_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSDEPRESS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cHSDEPRESS_1",
    "display" : "Geactiveerd wegens een matig verbeteringspotentieel.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un potentiel d'amélioration modéré."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines mittleren Verbesserungspotenzial."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSDEPRESS"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cHSDEPRESS_2",
    "display" : "Geactiveerd wegens een hoog verbeteringspotentieel.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un haut potentiel d'amélioration."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines hohen Verbesserungspotenzial."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSDEPRESS"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cHSFALLS_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSFALLS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cHSFALLS_1",
    "display" : "Geactiveerd wegens een matig risico op valincidenten.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque modéré de chutes."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von einem moderaten Sturzrisiko."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSFALLS"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cHSFALLS_2",
    "display" : "Geactiveerd wegens een hoog risico op valincidenten.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque élevé de chutes."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von einem hohen Sturzrisiko."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSFALLS"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cHSINSTITUTION_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSINSTITUTION"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cHSINSTITUTION_1",
    "display" : "Matig risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque modéré"
    },
    {
      "language" : "de",
      "value" : "Moderates Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSINSTITUTION"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cHSINSTITUTION_2",
    "display" : "Hoog risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque élevé"
    },
    {
      "language" : "de",
      "value" : "Hohes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSINSTITUTION"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cHSINSTITUTION_8",
    "display" : "In voorziening vóór de opname",
    "designation" : [{
      "language" : "fr",
      "value" : "Dans l'institution avant l'admission"
    },
    {
      "language" : "de",
      "value" : "In der Einrichtung vor der Aufnahme"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSINSTITUTION"
    },
    {
      "code" : "low",
      "valueDecimal" : 8
    },
    {
      "code" : "high",
      "valueDecimal" : 8
    }]
  },
  {
    "code" : "cHSPAIN_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cHSPAIN_1",
    "display" : "Geactiveerd wegens een matig verbeteringspotentieel.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un potentiel d'amélioration modéré."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines mittleren Verbesserungspotenzials."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cHSPAIN_2",
    "display" : "Geactiveerd wegens een hoog verbeteringspotentieel.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un potentiel d'amélioration élevé."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines hohen Verbesserungspotenzials."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cHSREADMISSION_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSREADMISSION"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cHSREADMISSION_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSREADMISSION"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cHSUNDERNUTRITION_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSUNDERNUTRITION"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cHSUNDERNUTRITION_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cHSUNDERNUTRITION"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cIADL_0",
    "display" : "Niet geactiveerd: geen mogelijkheid tot verbetering.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : pas de possibilité d'amélioration."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine Möglichkeit der Verbesserung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cIADL"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cIADL_1",
    "display" : "Geactiveerd op de mogelijkheid tot verbetering.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : possibilité d’amélioration."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: Möglichkeit der Verbesserung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cIADL"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHCRIM_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHCRIM"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHCRIM_1",
    "display" : "Geactiveerd om het risico op al dan niet gewelddadig crimineel gedrag te beperken.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour limiter le risque de comportement criminel violent ou non-violent."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um das Risiko von kriminellem und gewalttätigem Verhalten zu begrenzen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHCRIM"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHCTRLINT_0",
    "display" : "Niet geactiveerd: afwezigheid van fixatie, afzonderingskamer of acute control medication.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : absence de fixation, chambre d'isolement ou contrôle aigu de la médication."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine Fixierung, Isolationszimmer oder akute Kontrolle der Medikation."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHCTRLINT"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHCTRLINT_1",
    "display" : "Geactiveerd om vrijheidsbeperkende maatregelen te elimineren - personen die niet in een psychiatrische noodsituatie verkeren.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour éliminer des mesures limitant la liberté - personnes qui ne sont pas en situation d'urgence psychiatrique."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um die Freiheitsbeschränkenden Maßnahmen aufzuheben - Personen die sich nicht in einer akuten psychiatrischen Situation befinden."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHCTRLINT"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHCTRLINT_2",
    "display" : "Geactiveerd om de behoefte aan vrijheidsbeperkende maatregelen te elimineren - personen in een psychiatrische noodsituatie.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour éliminer le besoin de mesures limitant la liberté - personnes en situation d'urgence psychiatrique."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um die Freiheitsbeschränkenden Maßnahmen aufzuheben - Personen die sich in einer akuten psychiatrischen Situation befinden."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHCTRLINT"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHEDEMP_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHEDEMP"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHEDEMP_1",
    "display" : "Geactiveerd op hulp om een job te vinden of aan een opleidingsprogramma deel te nemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : aide pour trouver un job ou participer à un programme de formation."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: Braucht Unterstützung um eine Arbeitsstelle zu finden oder einem Weiterbildungsprogramm zu folgen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHEDEMP"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHEDEMP_2",
    "display" : "Geactiveerd om het risico op werkloosheid of schoolmoeheid te verminderen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour diminuer le risque de chômage ou lassitude scolaire."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um das Risiko einer Arbeitslosigkeit oder Schuldermüdung zu verringern."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHEDEMP"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHEXER_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHEXER"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHEXER_1",
    "display" : "Geactiveerd om de fysieke activiteit te verhogen, maar met nood aan extra aandacht wegens een medische aandoening.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour augmenter l'activité physique, mais nécessitant une attention particulière en raison d'une maladie."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um die physische Aktivität zu steigern, aufgrund einer Erkrankung jedoch eine zusätzliche Beobachtung benötigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHEXER"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHEXER_2",
    "display" : "Geactiveerd om de fysieke activiteit te verhogen bij personen die tot fysieke activiteit in staat zijn.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour augmenter l'activité physique chez les personnes capables d'activité physique."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um die physische Aktivität zu steigern bei Personen die dazu in der Lage sind;"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHEXER"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHFINAN_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHFINAN"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHFINAN_1",
    "display" : "Geactiveerd wegens het onvermogen om de persoonlijke financiën te beheren.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'une incapacité à gérer des finances personnelles."
    },
    {
      "language" : "de",
      "value" : "Aktiviert wegen der Unfähigkeit die eigenen finanziellen Angelegenheiten zu regeln."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHFINAN"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHFINAN_2",
    "display" : "Geactiveerd wegens financiële moeilijkheden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de difficultés financières."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von finanziellen Schwierigkeiten."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHFINAN"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHHARMOTH_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHHARMOTH"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHHARMOTH_1",
    "display" : "Geactiveerd wegens een matig risico op schade aan anderen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque modéré de dommages pour les autres."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines moderaten Risikos der Fremdgefährdung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHHARMOTH"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHHARMOTH_2",
    "display" : "Geactiveerd wegens een hoog risico op schade aan anderen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque élevé de dommages pour les autres."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines hohen Risikos der Fremdgefährdung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHHARMOTH"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHINFSUPP_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHINFSUPP"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHINFSUPP_1",
    "display" : "Geactiveerd wegens de behoefte aan ondersteuning naar aanleiding van psychische symptomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison du besoin de soutien en raison de symptômes psychologiques."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund der Notwendigkeit nach Unterstützung aufgrund von psychischen Symptomen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHINFSUPP"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHINFSUPP_2",
    "display" : "Geactiveerd wegens de behoefte aan functionele ondersteuning naar aanleiding van een fysieke beperking of een cognitief onvermogen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison du besoin de soutien fonctionnel en raison d'une limitation physique ou d'une incapacité cognitive."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund der Notwendigkeit nach einer funktionellen Unterstützung aufgrund einer physischen oder kognitiven Einschränkung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHINFSUPP"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHIPCON_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHIPCON"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHIPCON_1",
    "display" : "Geactiveerd om conflicten binnen specifieke relaties te beperken.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour limiter les conflits dans des relations spécifiques."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um Konflikte in spezifischen Beziehungen zu begrenzen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHIPCON"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHIPCON_2",
    "display" : "Geactiveerd om wijdverspreide conflicten te beperken.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour limiter les conflits généralisés."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um Konflikte generell zu begrenzen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHIPCON"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHMEDMGT_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHMEDMGT"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHMEDMGT_1",
    "display" : "Geactiveerd wegens het vroegtijdig stoppen van geneesmiddelen ten gevolge van bijwerkingen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un arrêt prématurés de médicaments suite à des effets secondaires."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines frühzeitigen Absetzens von Medikamenten aufgrund von Nebenwirkungen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHMEDMGT"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHMEDMGT_2",
    "display" : "Geactiveerd wegens problemen met geneesmiddelenbeheer en therapietrouw in verband met cognitieve stoornissen en positieve symptomen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de problèmes liés à la gestion des médicaments et à l'observance liée aux troubles cognitifs et aux symptômes positifs."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von Problem verbunden mit der Medikation im Zusammenhang mit kognitiven Einschränkungen und positiven Symptomen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHMEDMGT"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHPAIN_0",
    "display" : "Niet geactiveerd: geen pijn of minder dan dagelijks milde tot matige pijn.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activité : pas de douleur ou moins que la douleur quotidienne légère à modérée."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine Schmerzen oder weniger als leichte und moderate tägliche Schmerzen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHPAIN_1",
    "display" : "Geactiveerd met middelhoge prioriteit: dagelijkse pijn die omschreven wordt als mild of matig.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé avec une priorité moyenne : douleur quotidienne qui est décrite comme légère ou modérée."
    },
    {
      "language" : "de",
      "value" : "Aktiviert mit mittlerer Priorität: tägliche Schmerzen, die als leicht oder moderat beschrieben werden."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHPAIN_2",
    "display" : "Geactiveerd met hoge prioriteit: pijn die omschreven wordt als ernstig, afschuwelijk of ondraaglijk (ongeacht of de pijn dagelijks of minder vaak voorkomt).",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé avec une priorité élevée : douleur qui est décrite comme sérieux, horrible ou intolérable (que la douleur se produise tous les jours ou moins souvent)."
    },
    {
      "language" : "de",
      "value" : "Aktiviert mit hoher Priorität: Schmerzen, die als ernst, schrecklich und unerträglich beschrieben werden (unabhängig davon ob der Schmerz täglich oder weniger häufig auftritt)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHREHOSP_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHREHOSP"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHREHOSP_1",
    "display" : "Geactiveerd wegens een matig risico op heropname.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque modéré de réadmission."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines moderaten Rezidivrisikos."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHREHOSP"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHREHOSP_2",
    "display" : "Geactiveerd wegens een hoog risico op heropname.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque élevé de réadmission."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines hohen Rezidivrisikos."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHREHOSP"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHSELFCR_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSELFCR"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHSELFCR_1",
    "display" : "Geactiveerd wegens een matig risico op onvermogen tot zelfzorg.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque modéré d'incapacité à prendre soins de soi."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines moderaten Risikos der Unfähigkeit zur Selbstversorgung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSELFCR"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHSELFCR_2",
    "display" : "Geactiveerd wegens een hoog risico op onvermogen tot zelfzorg.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque élevé d'incapacité à prendre soins de soi."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines hohen Risikos der Unfähigkeit zur Selbstversorgung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSELFCR"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHSELFHA_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSELFHA"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHSELFHA_1",
    "display" : "Geactiveerd wegens een matig risico op zelfverwonding.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque modéré d'automutilation."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines moderaten Risikos der Selbstverletzung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSELFHA"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHSELFHA_2",
    "display" : "Geactiveerd wegens een hoog risico op zelfverwonding.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque élevé d'automutilation."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines hohen Risikos der Selbstverletzung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSELFHA"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHSLEEP_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSLEEP"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHSLEEP_1",
    "display" : "Geactiveerd wegens slaapstoornissen en een matige cognitieve stoornis.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de troubles du sommeil et d'une déficience cognitive modérée."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von Schlafstörungen und moderaten kognitiven Störungen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSLEEP"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHSLEEP_2",
    "display" : "Geactiveerd wegens slaapstoornissen en een ernstige cognitieve stoornis.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de troubles du sommeil et d'une déficience cognitive sévère."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von Schlafstörungen und ernsten kognitiven Störungen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSLEEP"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHSMOKE_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSMOKE"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHSMOKE_1",
    "display" : "Geactiveerd om het stoppen of verminderen met roken aan te moedigen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour encourager le sevrage ou la réduction du tabagisme."
    },
    {
      "language" : "de",
      "value" : "Aktiviert zur Rauchentwöhnung oder Reduzierung des Rauchens."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSMOKE"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHSMOKE_2",
    "display" : "Geactiveerd voor het aanpakken van ontwenningsverschijnselen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour traiter les symptômes de sevrage."
    },
    {
      "language" : "de",
      "value" : "Aktiviert zur Behandlung der Entzugssymptome."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSMOKE"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHSOCREL_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSOCREL"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHSOCREL_1",
    "display" : "Geactiveerd om nauwe vriendschappen en het familiale functioneren te verbeteren.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour améliorer les amitiés proches et le fonctionnement en famille."
    },
    {
      "language" : "de",
      "value" : "Aktiviert zur Verbesserung von engen Beziehungen und der Familienfunktion."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSOCREL"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHSOCREL_2",
    "display" : "Geactiveerd om sociaal isolement en verstoorde familierelaties te reduceren.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour réduire l'isolement social et les relations familiales altérées."
    },
    {
      "language" : "de",
      "value" : "Aktiviert zur Verringerung sozialer Isolierung und Störungen der familiären Beziehungen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSOCREL"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHSSDIS_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSSDIS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHSSDIS_1",
    "display" : "Geactiveerd wegens de behoefte aan ondersteuning bij ontslag.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un besoin de soutien après la sortie."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund des Bedarfs einer Begleitung nach der Entlassung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSSDIS"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHSUBUSE_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSUBUSE"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHSUBUSE_1",
    "display" : "Geactiveerd wegens een voorgeschiedenis van problematisch middelengebruik.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'antécédents d'usage problématique de substances."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von vergangenem Missbrauch von Substanzen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSUBUSE"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHSUBUSE_2",
    "display" : "Geactiveerd wegens het huidige problematisch middelengebruik.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de l'usage problématique actuel de substances."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von aktuellem Missbrauch von Substanzen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHSUBUSE"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHTRAUMA_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHTRAUMA"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHTRAUMA_1",
    "display" : "Geactiveerd om de impact van eerdere traumatische levensgebeurtenissen te beperken.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour limiter l'impact des événements de la vie traumatiques antérieurs."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um Einflüsse von früheren traumatischen Erlebnissen einzuschränken."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHTRAUMA"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHTRAUMA_2",
    "display" : "Geactiveerd om een pertinente veiligheidsbekommernis aan te pakken.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour répondre à un problème de sécurité pertinent."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um ein hohes Sicherheitsrisiko zu behandeln."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHTRAUMA"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMHWTMGT_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHWTMGT"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMHWTMGT_1",
    "display" : "Geactiveerd wegens een problematisch eetgedrag.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un comportement alimentaire problématique."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von problematischem Essensverhalten."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHWTMGT"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMHWTMGT_2",
    "display" : "Geactiveerd wegens een afwijkende lichaamsbouw.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'une morphologie différente."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund einer anderen Morphologie."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMHWTMGT"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cMOOD_0",
    "display" : "Niet geactiveerd: DRS-score = nul.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : score DRS = 0."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: DRS-score = 0."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMOOD"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cMOOD_1",
    "display" : "Geactiveerd wegens laag risico: DRS-score = één of twee.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque faible : score DRS = 1 ou 2."
    },
    {
      "language" : "de",
      "value" : "Aktiviert wegen leichtem Risiko: DRS-score = 1 oder 2."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMOOD"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cMOOD_2",
    "display" : "Geactiveerd wegens hoog risico: DRS-score = drie of hoger.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque élevé : score DRS = 3 ou +."
    },
    {
      "language" : "de",
      "value" : "Aktiviert wegen hohem Risiko: DRS-score = 3 oder mehr."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cMOOD"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cNUTR_0",
    "display" : "Niet geactiveerd: BMI-score = 22 of meer, geen gevaar voor ondervoeding.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : score IMC = 22 ou plus, pas de danger de malnutrition."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: BMI-Score = 22 oder mehr, keine Gefahr von Mangelernährung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cNUTR"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cNUTR_1",
    "display" : "Geactiveerd wegens matig risico (BMI-score = 19 tot 21) zonder gevaar voor plots overlijden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque modéré (Score IMC = 19 à 21) sans risque morbide."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines mittleren Risikos(BMI - Score = 19 bis 21) ohne Gefahr eines plötzlichen Todes."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cNUTR"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cNUTR_2",
    "display" : "Geactiveerd wegens hoog risico (BMI-score = lager dan 19) zonder gevaar voor plots overlijden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque élevé (Score IMC = inférieur à 19) sans risque morbide."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines hohen Risikos (BMI-Score = kleiner als 19) ohne Gefahr eines plötzlichen Todes."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cNUTR"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cORALHYG_0",
    "display" : "Niet geactiveerd, geen plaque en tandsteen zichtbaar.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé, pas de plaque ni de tartre visibles."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert, keine sichtbaren Plaque-oder Kalkablagerungen"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cORALHYG"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cORALHYG_1",
    "display" : "Geactiveerd om dagelijkse mondhygiëne te verbeteren.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour améliorer l'hygiène bucco-dentaire quotidienne."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um die tägliche Mundhygiene zu verbessern"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cORALHYG"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cPACTIV_0",
    "display" : "Niet geactiveerd: geen mogelijkheid tot verbetering.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : pas de possibilité d'amélioration."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine Möglichkeit der Verbesserung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPACTIV"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cPACTIV_1",
    "display" : "Geactiveerd op de mogelijkheid tot verbetering.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : possibilité d’amélioration."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: Möglichkeit der Verbesserung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPACTIV"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cPAIN_0",
    "display" : "Niet geactiveerd: geen lichte of hevige pijn.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : pas de douleur légère ou intense."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine leichten oder starken Schmerzen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cPAIN_1",
    "display" : "Geactiveerd als matige prioriteit wegens dagelijks lichte pijn.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé comme priorité modérée en raison de douleurs quotidiennes légères."
    },
    {
      "language" : "de",
      "value" : "Aktiviert mit mittlerer Priorität aufgrund von leichten täglichen Schmerzen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cPAIN_2",
    "display" : "Geactiveerd als hoge prioriteit wegens hevige, vreselijke of ondraaglijke pijn ongeacht de frequentie.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé comme priorité élevée en raison de douleurs intenses, terribles ou insupportables indépendamment de la fréquence."
    },
    {
      "language" : "de",
      "value" : "Aktiviert mit hoher Priorität aufgrund von starken, heftigen oder nichtaushaltbaren Schmerzen unabhängig von der Frequenz."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cPCDYS_0",
    "display" : "Niet geactiveerd: geen dyspneu of geen dyspneu in rust maar wel tijdens zware activiteiten.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : pas de dyspnée ou pas de dyspnée au repos mais bien durant des activités lourdes."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: Keine Dyspnoe oder keine Dyspnoe im Ruhezustand, wohl aber während anstrengenden Aktivitäten."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCDYS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cPCDYS_1",
    "display" : "Geactiveerd: dyspneu in rust of geen dyspneu in rust maar wel tijdens normale dagelijkse activiteiten.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : dyspnées au repos ou pas de dyspnée au repos mais bien durant des activités quotidiennes normales."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: Keine Dyspnoe oder Dyspnoe im Ruhezustand, wohl aber während normalen alltäglichen Aktivitäten."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCDYS"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cPCFATIG_0",
    "display" : "Niet geactiveerd: geen vermoeidheid.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : pas de fatigue."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine Müdigkeit."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCFATIG"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cPCFATIG_1",
    "display" : "Geactiveerd wegens een matig risico op vermoeidheid.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque modéré de fatigue."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von einem mittleren Risiko von Ermüdung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCFATIG"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cPCFATIG_2",
    "display" : "Geactiveerd wegens een ernstig risico op vermoeidheid.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque sévère de fatigue."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund von einem ernsten Risiko von Ermüdung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCFATIG"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cPCMOOD_0",
    "display" : "Niet geactiveerd: er zijn geen symptomen van stemmingsstoornissen aanwezig.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : il n'y a pas de présence de symptômes de troubles de l'humeur."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: Es treten keine Symptome einer affektiven Störung auf."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCMOOD"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cPCMOOD_1",
    "display" : "Geactiveerd: slechts 1 symptoom van stemmingsstoornissen aanwezig.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : présence seulement d'1 symptôme de troubles de l'humeur."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: Es tritt ein einziges Symptome einer affektiven Störung auf."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCMOOD"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cPCMOOD_2",
    "display" : "Geactiveerd: meerdere symptomen van stemmingsstoornissen aanwezig.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : présence de plusieurs symptômes de troubles de l'humeur."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: Es treten mehrere Symptome einer affektiven Störung auf."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCMOOD"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cPCNUTR_0",
    "display" : "Niet geactiveerd: geen gevaar voor ondervoeding.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : aucun danger de malnutrition."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine Gefahr von Mangelernährung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCNUTR"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cPCNUTR_1",
    "display" : "Geactiveerd wegens een laag risico: BMI-score is lager dan 21 maar geen recent gewichtsverlies.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque peu élevé : le score IMC est inférieur à 21 mais il n'y a pas de perte de poids récente."
    },
    {
      "language" : "de",
      "value" : "Aktiviert wegen geringem Risiko: BMI kleiner als 21, aber ohne kürzlichen Gewichtsverlust."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCNUTR"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cPCNUTR_2",
    "display" : "Geactiveerd wegens een hoog risico: BMI-score is lager dan 21 en gaat gepaard met recent gewichtsverlies.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un risque élevé : score IMC est inférieur à 21 mais est associé à une perte de poids récente."
    },
    {
      "language" : "de",
      "value" : "Aktiviert wegen erhöhtem Risiko: BMI kleiner als 21 begleitet von kürzlichem Gewichtsverlust."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCNUTR"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cPCPAIN_0",
    "display" : "Niet geactiveerd: de persoon ervaart geen of matige pijn zonder doorbraakpijn.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : la personne n'éprouve pas de douleur modérée ou une douleur modérée sans douleur paroxystique."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: die Person erlebt keine oder moderater Schmerzen ohne paroxysmale Schmerzen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cPCPAIN_1",
    "display" : "Geactiveerd: de persoon ervaart milde of matige pijn en doorbraakpijn (Pijnschaal code 2).",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : la personne éprouve une douleur légère ou modérée et des douleurs paroxystiques."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: die Person erlebt leichte oder moderate Schmerzen und paroxysmale Schmerzen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cPCPAIN_2",
    "display" : "Geactiveerd: de persoon ervaart ernstige of intense pijn en de pijn is al of niet constant aanwezig (Pijnschaal code 3 en 4).",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé : la personne éprouve une douleur sévère ou intense et la douleur n'est pas présente de façon constante (échelle de douleur code 3 ou 4)."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: die Person erlebt starke oder intensive Schmerzen und die Schmerzen sind nicht konstant anwesend (Schmerzskala 3 oder 4)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cPCSLEEP_0",
    "display" : "Niet geactiveerd: geen slaapstoornissen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : pas de troubles du sommeil."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: keine Schlafstörungen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCSLEEP"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cPCSLEEP_1",
    "display" : "Geactiveerd wegens minder kans op verbetering.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de moins de chance d'amélioration."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund einer geringen Chance auf Besserung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCSLEEP"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cPCSLEEP_2",
    "display" : "Geactiveerd wegens een grote kans op verbetering.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de plus de chance d'amélioration."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund einer großen Chance auf Besserung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPCSLEEP"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cPULCER_0",
    "display" : "Niet geactiveerd: geen decubitus en/of risicofactoren aanwezig.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : pas d'escarres et/ou de facteurs de risque."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: kein Dekubitus und/oder Risiko für einen Dekubitus."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cPULCER_1",
    "display" : "Geactiveerd wegens de aanwezigheid van een decubitus stadium II of hoger waarbij genezing het zorgdoel is.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de présence d'une escarre de stade II ou supérieur et pour lequel la guérison est le but des soins."
    },
    {
      "language" : "de",
      "value" : "Aktiviert wegen eines Dekubitus Stadium II oder mehr und bei dem es das Ziel der Pflege ist diesen zu heilen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cPULCER_2",
    "display" : "Geactiveerd wegens de aanwezigheid van een decubitus stadium I met risico om een decubitus stadium II of hoger te ontwikkelen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de présence d'une escarre de stade I avec un risque de développer une escarre de stade II ou supérieur."
    },
    {
      "language" : "de",
      "value" : "Aktiviert wegen eines Dekubitus Stadium I und bei dem die Gefahr eines Dekubitus Stadium II oder mehr besteht."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cPULCER_3",
    "display" : "Geactiveerd wegens de aanwezigheid van risicofactoren om decubitus te ontwikkelen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de présence de facteurs de risques de développer une escarre."
    },
    {
      "language" : "de",
      "value" : "Aktiviert wegen einem Risiko eines Dekubitus."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "cRESTR_0",
    "display" : "Niet geactiveerd: de bewegingsvrijheid van de persoon wordt niet beperkt door fixatiemateriaal.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : la liberté de mouvement de la personne n'est pas limitée par du matériel de contention."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: Die Bewegungsfreiheit der Person ist nicht durch freiheitsbeschränkende Maßnahmen eingeschränkt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cRESTR"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cRESTR_1",
    "display" : "Geactiveerd om fixatiemateriaal te verwijderen waarbij de persoon zelf (bijna) niet meer in staat is ‘middle loss’ of ‘early loss’ ADL-activiteiten uit te voeren.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour enlever une restriction physique chez une personne ne disposant presque plus d’une aptitude moyenne ou récemment amoindrie pour l’accomplissement des AVQ."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um eine freiheitsbeschränkende Maßnahme aufzuheben, wobei die Person nicht mehr oder kaum in der Lage ist ADLs auszuführen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cRESTR"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cRESTR_2",
    "display" : "Geactiveerd om fixatiemateriaal te verwijderen waarbij de persoon zelf nog enkele ‘middle loss’ of ‘early loss’ ADL-activiteiten kan uitvoeren.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour enlever une restriction physique chez une personne disposant encore d’une aptitude moyenne ou récemment amoindrie pour l’accomplissement des AVQ."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um eine freiheitsbeschränkende Maßnahme aufzuheben, wobei die Person kaum oder teilweise noch in der Lage ist ADLs auszuführen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cRESTR"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cRISK_0",
    "display" : "Niet geactiveerd: geen functionele achteruitgang met een verhoogd risico op opname in een voorziening tijdens de komende maanden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : pas de déclin fonctionnel avec un risque accru d'admission dans une institution au cours des mois prochains."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: Kein funktioneller Rückfall mit dem Risiko einer stationären Aufnahme in den nächsten Monaten."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cRISK"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cRISK_1",
    "display" : "Geactiveerd wegens functionele achteruitgang met een verhoogd risico op opname in een voorziening tijdens de komende maanden.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'un déclin fonctionnel avec un risque accru d'admission dans une institution au cours des mois prochains."
    },
    {
      "language" : "de",
      "value" : "Aktiviert: funktioneller Rückfall mit dem Risiko einer möglichen stationären Aufnahme in den nächsten Monaten."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cRISK"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cSOCFUNC_0",
    "display" : "Niet geactiveerd: normale sociale relaties of de persoon heeft geen redelijk cognitief niveau en is niet in staat anderen te begrijpen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : relations sociales normales ou la personne n'a pas un niveau cognitif raisonnable et n'est pas en mesure à comprendre les autres."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: normale soziale Beziehungen oder die Person hat kein rationales kognitives Niveau und ist nicht in der Lage andere zu verstehen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cSOCFUNC"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cSOCFUNC_1",
    "display" : "Geactiveerd voor follow-up van het zorgplan: de persoon heeft een redelijk cognitief niveau en voelt zich eenzaam of verontrust.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour le suivi du plan de soins : la personne a un niveau cognitif raisonnable et se sent solitaire ou inquiète."
    },
    {
      "language" : "de",
      "value" : "Aktiviert für eine Pflegeplanung: die Person hat ein rationales kognitives Niveau und fühlt sich einsam oder beunruhigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cSOCFUNC"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cURIN_0",
    "display" : "Niet geactiveerd : zwakke besluitvorming en/of beperkte cognitieve vaardigheden bij het begin van het onderzoek.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : processus décisionnel faible et/ou restrictions des aptitudes cognitives lors du début de la recherche."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: schwache Entscheidungsfindung und oder Einschränkungen der kognitiven Fähigkeiten bei dem Beginn einer Recherche."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cURIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cURIN_1",
    "display" : "Niet geactiveerd: continent bij het begin van het onderzoek.",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé : continent au début de la recherche."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: kontinent bei dem Beginn einer Recherche."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cURIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cURIN_2",
    "display" : "Geactiveerd om achteruitgang te voorkomen: hogere mate van achteruitgang verwacht.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour prévenir le declin : plus haut degré de declin attendu."
    },
    {
      "language" : "de",
      "value" : "Aktiviert um einen Rückfall vorzubeugen: starker Rückfall erwartet."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cURIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cURIN_3",
    "display" : "Geactiveerd om de blaasfunctie te bevorderen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé pour améliorer la fonction urinaire."
    },
    {
      "language" : "de",
      "value" : "Aktiviert zur Verbesserung der Blasenfunktionen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cURIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "cpHSADL_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cpHSADL"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cpHSADL_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cpHSADL"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cpHSDELIRIUM_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cpHSDELIRIUM"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cpHSDELIRIUM_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cpHSDELIRIUM"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cpHSPULCER_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cpHSPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cpHSPULCER_1",
    "display" : "Geactiveerd wegens een matig risico op decubitus.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison du risque modéré d'escarres."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines moderaten Risikos auf einen Dekubitus."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cpHSPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cpHSPULCER_2",
    "display" : "Geactiveerd wegens een hoog risico op decubitus.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison du risque élevé d'escarres."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund eines hohen Risikos auf einen Dekubitus."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cpHSPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "cpcPUIMP_0",
    "display" : "Niet geactiveerd: geen decubitus en/of risicofactoren aanwezig.",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé : pas de présence d'escarres et ou des facteurs de risque."
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert: kein Dekubitus und/oder Risiko für einen Dekubitus."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cpcPUIMP"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "cpcPUIMP_1",
    "display" : "Geactiveerd wegens een moeilijke verbetering van decubitus.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison d'une amélioration difficile de l'escarre."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund einer geringen Chance auf Besserung des Dekubitus."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cpcPUIMP"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "cpcPUIMP_2",
    "display" : "Geactiveerd wegens meer kans op verbetering van decubitus.",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé en raison de plus de chance d'amélioration de l'escarre."
    },
    {
      "language" : "de",
      "value" : "Aktiviert aufgrund einer guten Chance auf Besserung des Dekubitus."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "cpcPUIMP"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "ctHSADL_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Non activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "ctHSADL"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "ctHSADL_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "ctHSADL"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "ctHSDELIRIUM_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "ctHSDELIRIUM"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "ctHSDELIRIUM_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "ctHSDELIRIUM"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "ctHSPULCER_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "ctHSPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "ctHSPULCER_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "ctHSPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "rHSADL_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSADL"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "rHSADL_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSADL"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "rHSDELIRIUM_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSDELIRIUM"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "rHSDELIRIUM_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSDELIRIUM"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "rHSFALLS_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSFALLS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "rHSFALLS_1",
    "display" : "Matig risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque modéré"
    },
    {
      "language" : "de",
      "value" : "Moderates Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSFALLS"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "rHSFALLS_2",
    "display" : "Hoog risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque élevé"
    },
    {
      "language" : "de",
      "value" : "Hohes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSFALLS"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "rHSPULCER_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "rHSPULCER_1",
    "display" : "Matig risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque modéré"
    },
    {
      "language" : "de",
      "value" : "Moderates Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "rHSPULCER_2",
    "display" : "Hoog risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque élevé"
    },
    {
      "language" : "de",
      "value" : "Hohes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSPULCER"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "rHSREADMISSION_0",
    "display" : "Niet geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas activé"
    },
    {
      "language" : "de",
      "value" : "Nicht aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSREADMISSION"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "rHSREADMISSION_1",
    "display" : "Geactiveerd",
    "designation" : [{
      "language" : "fr",
      "value" : "Activé"
    },
    {
      "language" : "de",
      "value" : "Aktiviert"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "rHSREADMISSION"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sABS_0",
    "display" : "Geen tekenen van agressie",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas de signe d'agression"
    },
    {
      "language" : "de",
      "value" : "Keine Anzeichen von Aggressionen"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sABS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sABS_range_1_4",
    "display" : "Lichte tot matige agressie",
    "designation" : [{
      "language" : "fr",
      "value" : "Agression légère ou modérée"
    },
    {
      "language" : "de",
      "value" : "Leichte oder moderate Aggressionen"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sABS"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sABS_range_5_12",
    "display" : "Ernstige agressie",
    "designation" : [{
      "language" : "fr",
      "value" : "Agression sérieuse"
    },
    {
      "language" : "de",
      "value" : "Ernste Aggressionen"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sABS"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 12
    }]
  },
  {
    "code" : "sADLH_0",
    "display" : "Zelfstandig bij de 4 ADL-functies.",
    "designation" : [{
      "language" : "fr",
      "value" : "Indépendant pour les 4 fonctions AVQ."
    },
    {
      "language" : "de",
      "value" : "Selbständig für die 4 ADL-Funktionen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sADLH_1",
    "display" : "Tenminste toezicht bij één ADL-functie (en minder dan beperkte hulp bij alle 4 ADL-functies).",
    "designation" : [{
      "language" : "fr",
      "value" : "Supervision d'au moins une fonction AVQ (et moins qu’une assistance limitée pour les 4 fonctions AVQ)."
    },
    {
      "language" : "de",
      "value" : "Begleitung bei mindestens einer ADL-Funktion (und mindestens eine leichte Unterstützung bei den 4 ADL-Funktionen)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sADLH_2",
    "display" : "Beperkte hulp vereist bij 1 of meer van de 4 ADL-functies (en minder dan uitgebreide hulp bij alle 4 ADL-functies).",
    "designation" : [{
      "language" : "fr",
      "value" : "Assistance limitée exigée pour minimum une des 4 fonctions AVQ (et moins qu’une assistance étendue pour les toutes les 4 fonctions AVQ)."
    },
    {
      "language" : "de",
      "value" : "Leichte Unterstützung bei mindestens einer ADL-Funktion (und mindestens eine erweiterte Unterstützung bei den 4 ADL-Funktionen)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sADLH_3",
    "display" : "Tenminste uitgebreide hulp vereist bij de persoonlijke hygiëne en/of het toiletgebruik (en minder dan uitgebreide hulp vereist bij het eten en het zich verplaatsen).",
    "designation" : [{
      "language" : "fr",
      "value" : "Au moins une assistance importante exigée pour l’hygiène personnelle et/ou l’utilisation des toilettes (et moins qu’une assistance étendue exigée pour l’alimentation et le déplacement)."
    },
    {
      "language" : "de",
      "value" : "Unterstützung mindestens bei der Körpertoilette und/oder dem Toilettengang (und mindestens eine erweiterte Unterstützung zur Nahrungsaufnahme und Fortbewegung)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sADLH_4",
    "display" : "Uitgebreide hulp vereist bij het eten en/of het zich verplaatsen (geen totale afhankelijkheid bij het eten en het zich verplaatsen).",
    "designation" : [{
      "language" : "fr",
      "value" : "Assistance importante exigée pour l’alimentation et/ou le déplacement (pas de dépendance totale pour l’alimentation et/ou pour le déplacement)."
    },
    {
      "language" : "de",
      "value" : "Unterstützung mindestens bei der Nahrungsaufnahme und/oder der Fortbewegung (keine vollständige Unterstützung zur Nahrungsaufnahme und/oder Fortbewegung)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sADLH_5",
    "display" : "Totale afhankelijkheid bij het eten en/of het zich verplaatsen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Dépendance totale pour l’alimentation et/ou pour le déplacement."
    },
    {
      "language" : "de",
      "value" : "Vollständige Abhängigkeit bei der Nahrungsaufnahme und/oder der Fortbewegung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "sADLH_6",
    "display" : "Totale afhankelijkheid bij de 4 ADL-functies.",
    "designation" : [{
      "language" : "fr",
      "value" : "Dépendance totale pour les 4 fonctions AVQ."
    },
    {
      "language" : "de",
      "value" : "Vollständige Abhängigkeit für die 4 ADL-Funktionen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "sBMI_interval_0_18.5",
    "display" : "0-18.5",
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sBMI"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 18.5
    }]
  },
  {
    "code" : "sBMI_interval_18.5_25",
    "display" : "18.5-25",
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sBMI"
    },
    {
      "code" : "low",
      "valueDecimal" : 18.5
    },
    {
      "code" : "high",
      "valueDecimal" : 25
    }]
  },
  {
    "code" : "sBMI_interval_25_27",
    "display" : "25-27",
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sBMI"
    },
    {
      "code" : "low",
      "valueDecimal" : 25
    },
    {
      "code" : "high",
      "valueDecimal" : 27
    }]
  },
  {
    "code" : "sBMI_interval_27_30",
    "display" : "27-30",
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sBMI"
    },
    {
      "code" : "low",
      "valueDecimal" : 27
    },
    {
      "code" : "high",
      "valueDecimal" : 30
    }]
  },
  {
    "code" : "sBMI_interval_30_40",
    "display" : "30-40",
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sBMI"
    },
    {
      "code" : "low",
      "valueDecimal" : 30
    },
    {
      "code" : "high",
      "valueDecimal" : 40
    }]
  },
  {
    "code" : "sBMI_interval_40_99",
    "display" : "40-99",
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sBMI"
    },
    {
      "code" : "low",
      "valueDecimal" : 40
    },
    {
      "code" : "high",
      "valueDecimal" : 99
    }]
  },
  {
    "code" : "sCAGE_interval_0_2",
    "display" : "0-2",
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCAGE"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sCAGE_interval_2_5",
    "display" : "2-5",
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCAGE"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "sCHESS_0",
    "display" : "Stabiele gezondheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Santé stable"
    },
    {
      "language" : "de",
      "value" : "Stabile Gesundheit"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCHESS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sCHESS_1",
    "display" : "Minimale instabiliteit van de gezondheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Instabilité minimale de la santé"
    },
    {
      "language" : "de",
      "value" : "Minimale Instabilität der Gesundheit"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCHESS"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sCHESS_2",
    "display" : "Lage instabiliteit van de gezondheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Instabilité basse de la santé"
    },
    {
      "language" : "de",
      "value" : "Geringe Instabilität der Gesundheit"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCHESS"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sCHESS_3",
    "display" : "Matige instabiliteit van de gezondheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Instabilité modérée de la santé"
    },
    {
      "language" : "de",
      "value" : "Moderate Instabilität der Gesundheit"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCHESS"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sCHESS_4",
    "display" : "Hoge instabiliteit van de gezondheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Haute instabilité de la santé"
    },
    {
      "language" : "de",
      "value" : "Hohe Instabilität der Gesundheit"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCHESS"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sCHESS_5",
    "display" : "Zeer hoge instabiliteit van de gezondheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Très haute instabilité de la santé"
    },
    {
      "language" : "de",
      "value" : "Sehr hohe Instabilität der Gesundheit"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCHESS"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "sCOMM_0",
    "display" : "Intact",
    "designation" : [{
      "language" : "fr",
      "value" : "Intact"
    },
    {
      "language" : "de",
      "value" : "Intakt"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCOMM"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sCOMM_1",
    "display" : "Zo goed als intact",
    "designation" : [{
      "language" : "fr",
      "value" : "Pratiquement intact"
    },
    {
      "language" : "de",
      "value" : "Fast intakt"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCOMM"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sCOMM_2",
    "display" : "Licht verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin léger"
    },
    {
      "language" : "de",
      "value" : "Leichter Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCOMM"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sCOMM_3",
    "display" : "Licht tot matig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin léger à modéré"
    },
    {
      "language" : "de",
      "value" : "Leichter bis moderater Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCOMM"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sCOMM_4",
    "display" : "Matig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin modéré"
    },
    {
      "language" : "de",
      "value" : "Moderater Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCOMM"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sCOMM_5",
    "display" : "Matig tot ernstig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin modéré à important"
    },
    {
      "language" : "de",
      "value" : "Moderater bis ernster Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCOMM"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "sCOMM_6",
    "display" : "Ernstig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin important"
    },
    {
      "language" : "de",
      "value" : "Ernster Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCOMM"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "sCOMM_7",
    "display" : "Ernstig tot zeer ernstig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin important à très important"
    },
    {
      "language" : "de",
      "value" : "Ernst bis sehr ernster Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCOMM"
    },
    {
      "code" : "low",
      "valueDecimal" : 7
    },
    {
      "code" : "high",
      "valueDecimal" : 7
    }]
  },
  {
    "code" : "sCOMM_8",
    "display" : "Zeer ernstig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin très important"
    },
    {
      "language" : "de",
      "value" : "Sehr ernster Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCOMM"
    },
    {
      "code" : "low",
      "valueDecimal" : 8
    },
    {
      "code" : "high",
      "valueDecimal" : 8
    }]
  },
  {
    "code" : "sCPS_0",
    "display" : "Intact",
    "designation" : [{
      "language" : "fr",
      "value" : "Intact"
    },
    {
      "language" : "de",
      "value" : "Intakt"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sCPS_1",
    "display" : "Zo goed als intact",
    "designation" : [{
      "language" : "fr",
      "value" : "Pratiquement intact"
    },
    {
      "language" : "de",
      "value" : "Fast intakt"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sCPS_2",
    "display" : "Licht verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin léger"
    },
    {
      "language" : "de",
      "value" : "Leichter Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sCPS_3",
    "display" : "Matig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin modéré"
    },
    {
      "language" : "de",
      "value" : "Moderater Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sCPS_4",
    "display" : "Matig ernstig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin modéré à important"
    },
    {
      "language" : "de",
      "value" : "Moderater bis ernster Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sCPS_5",
    "display" : "Ernstig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin important"
    },
    {
      "language" : "de",
      "value" : "Ernster Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "sCPS_6",
    "display" : "Zeer ernstig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin très important"
    },
    {
      "language" : "de",
      "value" : "Sehr ernster Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "sCPS2_0",
    "display" : "Intact",
    "designation" : [{
      "language" : "fr",
      "value" : "Intact"
    },
    {
      "language" : "de",
      "value" : "Intakt"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS2"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sCPS2_1",
    "display" : "Intact",
    "designation" : [{
      "language" : "fr",
      "value" : "Intact"
    },
    {
      "language" : "de",
      "value" : "Intakt"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS2"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sCPS2_2",
    "display" : "Zo goed als intact",
    "designation" : [{
      "language" : "fr",
      "value" : "Pratiquement intact"
    },
    {
      "language" : "de",
      "value" : "Fast intakt"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS2"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sCPS2_3",
    "display" : "Zo goed als intact",
    "designation" : [{
      "language" : "fr",
      "value" : "Pratiquement intact"
    },
    {
      "language" : "de",
      "value" : "Fast intakt"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS2"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sCPS2_4",
    "display" : "Matig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin modéré"
    },
    {
      "language" : "de",
      "value" : "Moderater Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS2"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sCPS2_5",
    "display" : "Matig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin modéré"
    },
    {
      "language" : "de",
      "value" : "Moderater Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS2"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "sCPS2_6",
    "display" : "Ernstig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin important"
    },
    {
      "language" : "de",
      "value" : "Ernster Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS2"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "sCPS2_7",
    "display" : "Ernstig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin important"
    },
    {
      "language" : "de",
      "value" : "Ernster Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS2"
    },
    {
      "code" : "low",
      "valueDecimal" : 7
    },
    {
      "code" : "high",
      "valueDecimal" : 7
    }]
  },
  {
    "code" : "sCPS2_8",
    "display" : "Zeer ernstig verstoord",
    "designation" : [{
      "language" : "fr",
      "value" : "Déclin très important"
    },
    {
      "language" : "de",
      "value" : "Sehr ernster Rückgang"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sCPS2"
    },
    {
      "code" : "low",
      "valueDecimal" : 8
    },
    {
      "code" : "high",
      "valueDecimal" : 8
    }]
  },
  {
    "code" : "sDRS_range_0_14",
    "display" : "Hoe hoger de score (op een schaal van 0-14) hoe waarschijnlijker de aanwezigheid van een depressiestoornis.",
    "designation" : [{
      "language" : "fr",
      "value" : "Plus le score est élevé (sur une échelle de 0 à 14), plus il est probable qu'un trouble dépressif soit présent."
    },
    {
      "language" : "de",
      "value" : "Je höher der Score ist (auf der Skala 0-14), desto höher ist die Wahrscheinlichkeit einer Depression oder einer depressiven Verstimmung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sDRS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 14
    }]
  },
  {
    "code" : "sDbSI_0",
    "display" : "Beide zintuigen zijn intact.",
    "designation" : [{
      "language" : "fr",
      "value" : "Les 2 sens sont intacts."
    },
    {
      "language" : "de",
      "value" : "Beide Sinne sind intakt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sDbSI"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sDbSI_1",
    "display" : "Eén zintuig is intact en het andere zintuig is licht tot matig verstoord.",
    "designation" : [{
      "language" : "fr",
      "value" : "Un sens est intact et l'autre sens légèrement ou modérément perturbé."
    },
    {
      "language" : "de",
      "value" : "Ein Sinn ist intakt ein anderer Sinn ist leicht oder moderat beeinträchtigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sDbSI"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sDbSI_2",
    "display" : "Eén zintuig is intact en het andere zintuig is ernstig verstoord.",
    "designation" : [{
      "language" : "fr",
      "value" : "Un sens est intact et l'autre sens est sévèrement perturbé."
    },
    {
      "language" : "de",
      "value" : "Ein Sinn ist intakt ein anderer Sinn ist ernsthaft beeinträchtigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sDbSI"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sDbSI_3",
    "display" : "Beide zintuigen zijn licht tot matig verstoord.",
    "designation" : [{
      "language" : "fr",
      "value" : "Les 2 sens sont légèrement ou modérément perturbés."
    },
    {
      "language" : "de",
      "value" : "Beide Sinne sind leicht oder moderat beeinträchtigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sDbSI"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sDbSI_4",
    "display" : "Eén zintuig is licht tot matig verstoord en het andere zintuig is ernstig verstoord.",
    "designation" : [{
      "language" : "fr",
      "value" : "Un sens est légèrement ou modérément perturbé et l'autre sens est sévèrement perturbé."
    },
    {
      "language" : "de",
      "value" : "Ein Sinn ist leicht oder moderat beeinträchtigt und ein anderer Sinn ist ernsthaft beeinträchtigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sDbSI"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sDbSI_5",
    "display" : "Beide zintuigen zijn ernstig verstoord.",
    "designation" : [{
      "language" : "fr",
      "value" : "Les 2 sens sont sévèrement perturbé."
    },
    {
      "language" : "de",
      "value" : "Beide Sinne sind ernsthaft beeinträchtigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sDbSI"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "sFRAILTY_0",
    "display" : "Persoon is niet kwetsbaar",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne n'est pas vulnérable"
    },
    {
      "language" : "de",
      "value" : "Die Person ist nicht schutzbedürftig"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sFRAILTY"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sFRAILTY_range_0_1_0_9",
    "display" : "Hoe hoger de score (op een schaal van 0-1) hoe meer tekenen van kwetsbaarheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Plus le score est élevé (sur une échelle de 0 à 1), plus les signes de vulnérabilité sont nombreux"
    },
    {
      "language" : "de",
      "value" : "Je höher die Punktzahl (auf einer Skala von 0 bis 1), desto mehr Zeichen der Anfälligkeit sind vorhanden"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sFRAILTY"
    },
    {
      "code" : "low",
      "valueDecimal" : 0.1
    },
    {
      "code" : "high",
      "valueDecimal" : 0.9
    }]
  },
  {
    "code" : "sFRAILTY_1",
    "display" : "Persoon is kwetsbaar",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne est vulnérable"
    },
    {
      "language" : "de",
      "value" : "Die Person ist schutzbedürftig"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sFRAILTY"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sHSADLH_0",
    "display" : "Zelfstandig",
    "designation" : [{
      "language" : "fr",
      "value" : "Autonome"
    },
    {
      "language" : "de",
      "value" : "Selbstständig"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sHSADLH_1",
    "display" : "Toezicht vereist",
    "designation" : [{
      "language" : "fr",
      "value" : "Surveillance exigée"
    },
    {
      "language" : "de",
      "value" : "Begleitung"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sHSADLH_2",
    "display" : "Beperkte hulp vereist",
    "designation" : [{
      "language" : "fr",
      "value" : "Aide limitée exigée"
    },
    {
      "language" : "de",
      "value" : "Begrenzte Unterstützung"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sHSADLH_3",
    "display" : "Uitgebreide hulp vereist - 1",
    "designation" : [{
      "language" : "fr",
      "value" : "Aide élargie exigée -1"
    },
    {
      "language" : "de",
      "value" : "Verstärkte Unterstützung -1"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sHSADLH_4",
    "display" : "Uitgebreide hulp vereist - 2",
    "designation" : [{
      "language" : "fr",
      "value" : "Aide élargie exigée -2"
    },
    {
      "language" : "de",
      "value" : "Maximale Unterstützung"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sHSADLH_5",
    "display" : "Afhankelijk",
    "designation" : [{
      "language" : "fr",
      "value" : "Dépendant"
    },
    {
      "language" : "de",
      "value" : "Abhängigkeit"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "sHSADLH_6",
    "display" : "Volledig afhankelijk",
    "designation" : [{
      "language" : "fr",
      "value" : "Totalement dépendant"
    },
    {
      "language" : "de",
      "value" : "Vollständige Abhängigkeit"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSADLH"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "sHSPAIN_0",
    "display" : "Geen pijn",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas de douleur"
    },
    {
      "language" : "de",
      "value" : "Keine Schmerzen"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sHSPAIN_1",
    "display" : "Pijn aanwezig maar niet in de laatste 3 dagen vertoond.",
    "designation" : [{
      "language" : "fr",
      "value" : "douleur présente mais pas au cours des 3 derniers jours."
    },
    {
      "language" : "de",
      "value" : "Schmerzen vorhanden aber nicht innerhalb der letzten 3 Tage."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sHSPAIN_2",
    "display" : "Matige pijn in de laatste 3 dagen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Douleur modérée au cours des 3 derniers jours."
    },
    {
      "language" : "de",
      "value" : "Moderate Schmerzen innerhalb der letzten 3 Tage."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sHSPAIN_3",
    "display" : "Ernstige pijn in de laatste 3 dagen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Douleur sévère au cours des 3 derniers jours."
    },
    {
      "language" : "de",
      "value" : "Ernsthafte Schmerzen innerhalb der letzten 3 Tage."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sHSPAIN_4",
    "display" : "Vreselijke of ondraaglijke pijn in de laatste 3 dagen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Douleur terrible ou atroce au cours des 3 derniers jours."
    },
    {
      "language" : "de",
      "value" : "Starke nicht aushaltbare Schmerzen innerhalb der letzten 3 Tage."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sHSPURS_0",
    "display" : "Zeer laag risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque très faible"
    },
    {
      "language" : "de",
      "value" : "Sehr geringes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sHSPURS_1",
    "display" : "Laag risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque faible"
    },
    {
      "language" : "de",
      "value" : "Geringes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sHSPURS_2",
    "display" : "Laag risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque faible"
    },
    {
      "language" : "de",
      "value" : "Geringes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sHSPURS_3",
    "display" : "Matig risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque modéré"
    },
    {
      "language" : "de",
      "value" : "Moderates Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sHSPURS_4",
    "display" : "Hoog risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque élevé"
    },
    {
      "language" : "de",
      "value" : "Hohes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sHSPURS_5",
    "display" : "Hoog risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque élevé"
    },
    {
      "language" : "de",
      "value" : "Hohes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "sHSPURS_6",
    "display" : "Zeer hoog risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque très élevé"
    },
    {
      "language" : "de",
      "value" : "Sehr hohes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "sHSPURS_7",
    "display" : "Zeer hoog risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque très élevé"
    },
    {
      "language" : "de",
      "value" : "Sehr hohes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 7
    },
    {
      "code" : "high",
      "valueDecimal" : 7
    }]
  },
  {
    "code" : "sHSPURS_8",
    "display" : "Zeer hoog risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque très élevé"
    },
    {
      "language" : "de",
      "value" : "Sehr hohes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sHSPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 8
    },
    {
      "code" : "high",
      "valueDecimal" : 8
    }]
  },
  {
    "code" : "sIADLCH_0",
    "display" : "Geen problemen",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas de problème"
    },
    {
      "language" : "de",
      "value" : "Keine Probleme"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sIADLCH"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sIADLCH_1",
    "display" : "Een enkel probleem",
    "designation" : [{
      "language" : "fr",
      "value" : "Un seul problème"
    },
    {
      "language" : "de",
      "value" : "Ein einziges Problem"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sIADLCH"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sIADLCH_2",
    "display" : "Twee of drie problemen",
    "designation" : [{
      "language" : "fr",
      "value" : "2 ou 3 problèmes"
    },
    {
      "language" : "de",
      "value" : "2 oder 3 Probleme"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sIADLCH"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sIADLCH_3",
    "display" : "Vier of meer problemen",
    "designation" : [{
      "language" : "fr",
      "value" : "4 ou plus de 4 problèmes"
    },
    {
      "language" : "de",
      "value" : "4 oder mehr Probleme"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sIADLCH"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sIADLCH_4",
    "display" : "Soms afhankelijk",
    "designation" : [{
      "language" : "fr",
      "value" : "Parfois dépendant"
    },
    {
      "language" : "de",
      "value" : "Manchmal abhängig"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sIADLCH"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sIADLCH_5",
    "display" : "Meestal afhankelijk",
    "designation" : [{
      "language" : "fr",
      "value" : "Souvent dépendant"
    },
    {
      "language" : "de",
      "value" : "Meistens abhängig"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sIADLCH"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "sIADLCH_6",
    "display" : "Altijd afhankelijk",
    "designation" : [{
      "language" : "fr",
      "value" : "Toujours dépendant"
    },
    {
      "language" : "de",
      "value" : "Immer abhängig"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sIADLCH"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "sPAIN_0",
    "display" : "Geen pijn",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas de douleur"
    },
    {
      "language" : "de",
      "value" : "Keine Schmerzen"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sPAIN_1",
    "display" : "Minder dan dagelijks pijn",
    "designation" : [{
      "language" : "fr",
      "value" : "Douleur non journalière"
    },
    {
      "language" : "de",
      "value" : "Schmerzen (nicht täglich)"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "sPAIN_2",
    "display" : "Dagelijks matige pijn",
    "designation" : [{
      "language" : "fr",
      "value" : "Douleur journalière modérée"
    },
    {
      "language" : "de",
      "value" : "Tägliche mittlere Schmerzen"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sPAIN_3",
    "display" : "Dagelijks ernstige pijn",
    "designation" : [{
      "language" : "fr",
      "value" : "Douleur journalière sévère"
    },
    {
      "language" : "de",
      "value" : "Tägliche starke Schmerzen"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sPAIN_4",
    "display" : "Dagelijks vreselijke of ondraaglijke pijn",
    "designation" : [{
      "language" : "fr",
      "value" : "Douleur journalière atroce ou insupportable"
    },
    {
      "language" : "de",
      "value" : "Tägliche nichtaushaltbare Schmerzen"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sPAIN"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sPURS_0",
    "display" : "Zeer laag risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque très faible"
    },
    {
      "language" : "de",
      "value" : "Sehr geringes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sPURS_1_2",
    "display" : "Laag risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque faible"
    },
    {
      "language" : "de",
      "value" : "Geringes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sPURS_3",
    "display" : "Matig risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque modéré"
    },
    {
      "language" : "de",
      "value" : "Moderates Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "sPURS_4_5",
    "display" : "Hoog risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque élevé"
    },
    {
      "language" : "de",
      "value" : "Hohes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "sPURS_6_7_8",
    "display" : "Zeer hoog risico",
    "designation" : [{
      "language" : "fr",
      "value" : "Risque très élevé"
    },
    {
      "language" : "de",
      "value" : "Sehr hohes Risiko"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sPURS"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 8
    }]
  },
  {
    "code" : "sSRMOOD_0",
    "display" : "Geen verstoring van de gemoedstoestand",
    "designation" : [{
      "language" : "fr",
      "value" : "Pas de perturbation de l’humeur"
    },
    {
      "language" : "de",
      "value" : "keine"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sSRMOOD"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "sSRMOOD_range_1_2",
    "display" : "Milde verstoring van de gemoedstoestand",
    "designation" : [{
      "language" : "fr",
      "value" : "Perturbation légère de l’humeur"
    },
    {
      "language" : "de",
      "value" : "mild"
    },
    {
      "language" : "en",
      "value" : "mild"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sSRMOOD"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "sSRMOOD_range_3_4",
    "display" : "Matige verstoring van de gemoedstoestand",
    "designation" : [{
      "language" : "fr",
      "value" : "Perturbation modérée de l’humeur"
    },
    {
      "language" : "de",
      "value" : "mäßig"
    },
    {
      "language" : "en",
      "value" : "Moderate"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sSRMOOD"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "sSRMOOD_range_5_9",
    "display" : "Ernstige verstoring van de gemoedstoestand",
    "designation" : [{
      "language" : "fr",
      "value" : "Perturbation sévère de l’humeur"
    },
    {
      "language" : "de",
      "value" : "schwer"
    },
    {
      "language" : "en",
      "value" : "severe"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "sSRMOOD"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 9
    }]
  },
  {
    "code" : "scr_02_range_0_0.49",
    "display" : "Deze persoon heeft geen IADL-problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne ne présente aucun problème AIVQ."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat keine IATL-Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_02"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0.49
    }]
  },
  {
    "code" : "scr_02_range_0.50_1.49",
    "display" : "Deze persoon heeft zeer beperkte IADL-problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des problèmes AIVQ très limités."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat sehr beschränkte IATL-Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_02"
    },
    {
      "code" : "low",
      "valueDecimal" : 0.5
    },
    {
      "code" : "high",
      "valueDecimal" : 1.49
    }]
  },
  {
    "code" : "scr_02_range_1.50_2.49",
    "display" : "Deze persoon heeft beperkte IADL-problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des problèmes AIVQ limités."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat beschränkte IATL-Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_02"
    },
    {
      "code" : "low",
      "valueDecimal" : 1.5
    },
    {
      "code" : "high",
      "valueDecimal" : 2.49
    }]
  },
  {
    "code" : "scr_02_range_2.50_3.49",
    "display" : "Deze persoon heeft matige IADL-problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des problèmes AIVQ modérés."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat mäßige IATL-Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_02"
    },
    {
      "code" : "low",
      "valueDecimal" : 2.5
    },
    {
      "code" : "high",
      "valueDecimal" : 3.49
    }]
  },
  {
    "code" : "scr_02_range_3.50_4.49",
    "display" : "Deze persoon heeft matig ernstige IADL-problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des problèmes AIVQ modérés à importants."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat mäßig ernsthafte IATL-Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_02"
    },
    {
      "code" : "low",
      "valueDecimal" : 3.5
    },
    {
      "code" : "high",
      "valueDecimal" : 4.49
    }]
  },
  {
    "code" : "scr_02_range_4.50_5.49",
    "display" : "Deze persoon heeft ernstige IADL-problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des problèmes AIVQ importants."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat ernsthafte IATL-Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_02"
    },
    {
      "code" : "low",
      "valueDecimal" : 4.5
    },
    {
      "code" : "high",
      "valueDecimal" : 5.49
    }]
  },
  {
    "code" : "scr_02_range_5.50_6",
    "display" : "Deze persoon heeft zeer ernstige IADL-problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des problèmes AIVQ très importants."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat sehr ernsthafte IATL-Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_02"
    },
    {
      "code" : "low",
      "valueDecimal" : 5.5
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "scr_03_0",
    "display" : "Zelfstandig bij de 4 ADL-functies.",
    "designation" : [{
      "language" : "fr",
      "value" : "Indépendant pour les 4 fonctions AVQ."
    },
    {
      "language" : "de",
      "value" : "Selbstständig bei allen 4 ATL-Funktionen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_03"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "scr_03_1",
    "display" : "Tenminste toezicht bij één ADL-functie (en minder dan beperkte hulp bij alle 4 ADL-functies).",
    "designation" : [{
      "language" : "fr",
      "value" : "Supervision pour au moins une fonction AVQ (et moins qu’assistance partielle ou limitée pour les 4 fonctions AVQ)."
    },
    {
      "language" : "de",
      "value" : "Mindestens Aufsicht bei einer ATL-Funktion (und weniger als beschränkte Hilfe bei allen 4 ATL-Funktionen)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_03"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "scr_03_2",
    "display" : "Beperkte hulp vereist bij 1 of meer van de 4 ADL-functies ( en minder dan uitgebreide hulp bij alle 4 ADL-functies).",
    "designation" : [{
      "language" : "fr",
      "value" : "Assistance limitée pour minimum une des 4 fonctions AVQ (et moins qu’assistance étendue pour les 4 fonctions AVQ)."
    },
    {
      "language" : "de",
      "value" : "Beschränkte Hilfe erforderlich bei 1 oder mehr ATL-Funktionen (und weniger als umfangreiche Hilfe bei allen 4 ATL-Funktionen)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_03"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "scr_03_3",
    "display" : "Tenminste uitgebreide hulp vereist bij de persoonlijke hygiëne en het toiletgebruik (en minder dan uitgebreide hulp vereist bij het eten en het zich verplaatsen).",
    "designation" : [{
      "language" : "fr",
      "value" : "Assistance importante exigée pour au moins l’hygiène personnelle et l’utilisation des toilettes (et moins qu’assistance étendue exigée pour l’alimentation et le déplacement)."
    },
    {
      "language" : "de",
      "value" : "Mindestens umfangreiche Hilfe erforderlich bei der persönlichen Hygiene und dem Verrichten der Notdurft (und weniger als umfangreiche Hilfe erforderlich beim Essen und der Fortbewegung)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_03"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "scr_03_4",
    "display" : "Uitgebreide hulp vereist bij het eten of het zich verplaatsen (geen totale afhankelijkheid bij het eten en het zich verplaatsen).",
    "designation" : [{
      "language" : "fr",
      "value" : "Assistance importante exigée pour l’alimentation et le déplacement (pas de dépendance totale pour l’alimentation et/ou pour le déplacement)."
    },
    {
      "language" : "de",
      "value" : "Umfangreiche Hilfe erforderlich beim Essen und der Fortbewegung (keine absolute Abhängigkeit beim Essen und der Fortbewegung)."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_03"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "scr_03_5",
    "display" : "Totale afhankelijkheid bij het eten en/of het zich verplaatsen.",
    "designation" : [{
      "language" : "fr",
      "value" : "Dépendance totale pour l’alimentation et/ou pour le déplacement."
    },
    {
      "language" : "de",
      "value" : "Absolute Abhängigkeit beim Essen und/oder der Fortbewegung."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_03"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "scr_03_6",
    "display" : "Totale afhankelijkheid bij de 4 ADL-functies.",
    "designation" : [{
      "language" : "fr",
      "value" : "Dépendance totale pour les 4 fonctions AVQ."
    },
    {
      "language" : "de",
      "value" : "Absolute Abhängigkeit bei allen 4 ATL-Funktionen."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_03"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "scr_04_0",
    "display" : "De cognitieve status van deze persoon is intact.",
    "designation" : [{
      "language" : "fr",
      "value" : "Le statut cognitif de la personne est intact."
    },
    {
      "language" : "de",
      "value" : "Der kognitive Status dieser Person ist intakt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_04"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "scr_04_1",
    "display" : "De cognitieve status van deze persoon is borderline intact.",
    "designation" : [{
      "language" : "fr",
      "value" : "Le statut cognitif de la personne présente un déclin très léger."
    },
    {
      "language" : "de",
      "value" : "Der kognitive Status dieser Person ist gerade noch intakt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_04"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "scr_04_2",
    "display" : "De cognitieve status van deze persoon is licht verstoord.",
    "designation" : [{
      "language" : "fr",
      "value" : "Le statut cognitif de la personne présente un déclin léger."
    },
    {
      "language" : "de",
      "value" : "Der kognitive Status dieser Person ist leicht beeinträchtigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_04"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "scr_04_3",
    "display" : "De cognitieve status van deze persoon is matig verstoord.",
    "designation" : [{
      "language" : "fr",
      "value" : "Le statut cognitif de la personne présente un déclin modéré."
    },
    {
      "language" : "de",
      "value" : "Der kognitive Status dieser Person ist mäßig beeinträchtigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_04"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "scr_04_4",
    "display" : "De cognitieve status van deze persoon is matig ernstig verstoord.",
    "designation" : [{
      "language" : "fr",
      "value" : "Le statut cognitif de la personne présente un déclin modéré à important."
    },
    {
      "language" : "de",
      "value" : "Der kognitive Status dieser Person ist mäßig ernsthaft beeinträchtigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_04"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "scr_04_5",
    "display" : "De cognitieve status van deze persoon is ernstig verstoord.",
    "designation" : [{
      "language" : "fr",
      "value" : "Le statut cognitif de la personne présente un déclin important."
    },
    {
      "language" : "de",
      "value" : "Der kognitive Status dieser Person ist ernsthaft beeinträchtigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_04"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "scr_04_6",
    "display" : "De cognitieve status van deze persoon is zeer ernstig verstoord.",
    "designation" : [{
      "language" : "fr",
      "value" : "Le statut cognitif de la personne présente un déclin très important."
    },
    {
      "language" : "de",
      "value" : "Der kognitive Status dieser Person ist sehr ernsthaft beeinträchtigt."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_04"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "scr_05_0",
    "display" : "Deze persoon heeft geen van de genoemde psychische problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne ne présente aucun trouble psychique."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat keines der genannten psychischen Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_05"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "scr_05_1.5",
    "display" : "Deze persoon heeft één van de genoemde psychische problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente un trouble psychique avéré."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat eines der genannten psychischen Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_05"
    },
    {
      "code" : "low",
      "valueDecimal" : 1.5
    },
    {
      "code" : "high",
      "valueDecimal" : 1.5
    }]
  },
  {
    "code" : "scr_05_3",
    "display" : "Deze persoon heeft twee van de genoemde psychische problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente deux troubles psychiques avérés."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat zwei der genannten psychischen Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_05"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "scr_05_4.5",
    "display" : "Deze persoon heeft drie van de genoemde psychische problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente trois troubles psychiques avérés."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat drei der genannten psychischen Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_05"
    },
    {
      "code" : "low",
      "valueDecimal" : 4.5
    },
    {
      "code" : "high",
      "valueDecimal" : 4.5
    }]
  },
  {
    "code" : "scr_05_6",
    "display" : "Deze persoon heeft vier of vijf van de genoemde psychische problemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente quatre ou cinq troubles psychiques avérés."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat vier oder fünf der genannten psychischen Probleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_05"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "scr_06_0",
    "display" : "Deze persoon heeft geen gedragsproblemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne ne présente aucun trouble du comportement."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat kein Verhaltensproblem."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_06"
    },
    {
      "code" : "low",
      "valueDecimal" : 0
    },
    {
      "code" : "high",
      "valueDecimal" : 0
    }]
  },
  {
    "code" : "scr_06_1",
    "display" : "Deze persoon heeft zeer beperkte gedragsproblemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des troubles du comportement très limités."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat ein sehr beschränktes Verhaltensproblem."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_06"
    },
    {
      "code" : "low",
      "valueDecimal" : 1
    },
    {
      "code" : "high",
      "valueDecimal" : 1
    }]
  },
  {
    "code" : "scr_06_2",
    "display" : "Deze persoon heeft beperkte gedragsproblemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des troubles du comportement limités."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat beschränkte Verhaltensprobleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_06"
    },
    {
      "code" : "low",
      "valueDecimal" : 2
    },
    {
      "code" : "high",
      "valueDecimal" : 2
    }]
  },
  {
    "code" : "scr_06_3",
    "display" : "Deze persoon heeft matige gedragsproblemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des troubles du comportement modérés."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat mäßige Verhaltensprobleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_06"
    },
    {
      "code" : "low",
      "valueDecimal" : 3
    },
    {
      "code" : "high",
      "valueDecimal" : 3
    }]
  },
  {
    "code" : "scr_06_4",
    "display" : "Deze persoon heeft matig ernstige gedragsproblemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des troubles du comportement modérés à importants."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat mäßig ernsthafte Verhaltensprobleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_06"
    },
    {
      "code" : "low",
      "valueDecimal" : 4
    },
    {
      "code" : "high",
      "valueDecimal" : 4
    }]
  },
  {
    "code" : "scr_06_5",
    "display" : "Deze persoon heeft ernstige gedragsproblemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des troubles du comportement importants."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat ernsthafte Verhaltensprobleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_06"
    },
    {
      "code" : "low",
      "valueDecimal" : 5
    },
    {
      "code" : "high",
      "valueDecimal" : 5
    }]
  },
  {
    "code" : "scr_06_6",
    "display" : "Deze persoon heeft zeer ernstige gedragsproblemen.",
    "designation" : [{
      "language" : "fr",
      "value" : "La personne présente des troubles du comportement très importants."
    },
    {
      "language" : "de",
      "value" : "Diese Person hat sehr ernsthafte Verhaltensprobleme."
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "result"
    },
    {
      "code" : "score",
      "valueCode" : "section_06"
    },
    {
      "code" : "low",
      "valueDecimal" : 6
    },
    {
      "code" : "high",
      "valueDecimal" : 6
    }]
  },
  {
    "code" : "MH",
    "display" : "Mental Health",
    "designation" : [{
      "language" : "fr",
      "value" : "Mental Health"
    },
    {
      "language" : "en",
      "value" : "Mental Health"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "CMH",
    "display" : "Community mental Health",
    "designation" : [{
      "language" : "fr",
      "value" : "Community mental Health"
    },
    {
      "language" : "en",
      "value" : "Community mental Health"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "HC",
    "display" : "Home Care",
    "designation" : [{
      "language" : "fr",
      "value" : "Home Care"
    },
    {
      "language" : "en",
      "value" : "Home Care"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "AC-DA",
    "display" : "Acute Care - Discharge Assessment",
    "designation" : [{
      "language" : "fr",
      "value" : "Acute Care - Discharge Assessment"
    },
    {
      "language" : "en",
      "value" : "Acute Care - Discharge Assessment"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "AC-CGAP",
    "display" : "Acute Care - Comprehensive Geriatric Assessment Pre-morbid",
    "designation" : [{
      "language" : "fr",
      "value" : "Acute Care - Comprehensive Geriatric Assessment Pre-morbid"
    },
    {
      "language" : "en",
      "value" : "Acute Care - Comprehensive Geriatric Assessment Pre-morbid"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "AC-CGAA",
    "display" : "Acute Care - Comprehensive Geriatric Assessment Admission",
    "designation" : [{
      "language" : "fr",
      "value" : "Acute Care - Comprehensive Geriatric Assessment Admission"
    },
    {
      "language" : "en",
      "value" : "Acute Care - Comprehensive Geriatric Assessment Admission"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "AC-CGAR",
    "display" : "Acute Care – Comprehensive Geriatric Assessment Review",
    "designation" : [{
      "language" : "fr",
      "value" : "Acute Care – Comprehensive Geriatric Assessment Review"
    },
    {
      "language" : "en",
      "value" : "Acute Care – Comprehensive Geriatric Assessment Review"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "AC-CGAD",
    "display" : "Acute Care – Comprehensive Geriatric Discharge",
    "designation" : [{
      "language" : "fr",
      "value" : "Acute Care – Comprehensive Geriatric Discharge"
    },
    {
      "language" : "en",
      "value" : "Acute Care – Comprehensive Geriatric Discharge"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "AC-AA",
    "display" : "Acute care – Admission Assessment",
    "designation" : [{
      "language" : "fr",
      "value" : "Acute care – Admission Assessment"
    },
    {
      "language" : "en",
      "value" : "Acute care – Admission Assessment"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "AC-RA",
    "display" : "Acute care – Review Assessment",
    "designation" : [{
      "language" : "fr",
      "value" : "Acute care – Review Assessment"
    },
    {
      "language" : "en",
      "value" : "Acute care – Review Assessment"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "LTFC",
    "display" : "Long term Care facilities",
    "designation" : [{
      "language" : "fr",
      "value" : "Long term Care facilities"
    },
    {
      "language" : "en",
      "value" : "Long term Care facilities"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "PC",
    "display" : "Palliative Care",
    "designation" : [{
      "language" : "fr",
      "value" : "Palliative Care"
    },
    {
      "language" : "en",
      "value" : "Palliative Care"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "BelRAI Screener",
    "display" : "BelRAI Screener",
    "designation" : [{
      "language" : "fr",
      "value" : "BelRAI Screener"
    },
    {
      "language" : "en",
      "value" : "BelRAI Screener"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "Palliative Screener",
    "display" : "Palliative Screener",
    "designation" : [{
      "language" : "fr",
      "value" : "Palliative Screener"
    },
    {
      "language" : "en",
      "value" : "Palliative Screener"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "instrument"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "FunctionalPerformance",
    "display" : "Functioneel presteren",
    "designation" : [{
      "language" : "fr",
      "value" : "Performance fonctionnelle"
    },
    {
      "language" : "de",
      "value" : "Körperlichen Aktivität"
    },
    {
      "language" : "en",
      "value" : "Functional Performance"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap-domain"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "CognitionMentalHealth",
    "display" : "Cognitie en geestelijke gezondheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Facultés cognitives et mentales"
    },
    {
      "language" : "de",
      "value" : "Kognitiven und geistigen Fähigkeiten"
    },
    {
      "language" : "en",
      "value" : "Cognition MentalHealth"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap-domain"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "SocialLife",
    "display" : "Sociaal leven",
    "designation" : [{
      "language" : "fr",
      "value" : "Vie sociale"
    },
    {
      "language" : "de",
      "value" : "Soziale Aspekte"
    },
    {
      "language" : "en",
      "value" : "Social Life"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap-domain"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "ClinicalProblems",
    "display" : "Klinische complicaties",
    "designation" : [{
      "language" : "fr",
      "value" : "Problèmes cliniques"
    },
    {
      "language" : "de",
      "value" : "Klinische Probleme"
    },
    {
      "language" : "en",
      "value" : "Clinical Problems"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap-domain"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "Safety",
    "display" : "Veiligheid",
    "designation" : [{
      "language" : "fr",
      "value" : "Sécurité"
    },
    {
      "language" : "de",
      "value" : "Sicherheit"
    },
    {
      "language" : "en",
      "value" : "Safety"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap-domain"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "EconomicFactors",
    "display" : "Economische factoren",
    "designation" : [{
      "language" : "fr",
      "value" : "Facteurs économiques"
    },
    {
      "language" : "de",
      "value" : "Wirtschaftliche Faktoren"
    },
    {
      "language" : "en",
      "value" : "Economic Factors"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap-domain"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "Autonomy",
    "display" : "Autonomie",
    "designation" : [{
      "language" : "fr",
      "value" : "Autonomie"
    },
    {
      "language" : "de",
      "value" : "Autonomie"
    },
    {
      "language" : "en",
      "value" : "Autonomy"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap-domain"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "HealthPromotion",
    "display" : "Gezondheidspromotie",
    "designation" : [{
      "language" : "fr",
      "value" : "Promotion de la santé"
    },
    {
      "language" : "de",
      "value" : "Gesundheitsförderung"
    },
    {
      "language" : "en",
      "value" : "Health Promotion"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "cap-domain"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  },
  {
    "code" : "BelRAI",
    "display" : "BelRAI",
    "designation" : [{
      "language" : "fr",
      "value" : "BelRAI"
    }],
    "property" : [{
      "code" : "kind",
      "valueString" : "category"
    },
    {
      "code" : "inCareSet",
      "valueBoolean" : true
    }]
  }]
}

```
