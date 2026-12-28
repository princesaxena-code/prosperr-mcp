elem => {
        var a = 0;
        //1.04.03
        var DivInc10PerQ1 = 0.0;
        var DivInc10PerQ2 = 0.0;
        var DivInc10PerQ3 = 0.0;
        var DivInc10PerQ4 = 0.0;
        var DivInc10PerQ5 = 0.0;
        var TaxDiv10PerQ1 = 0.0;
        var TaxDiv10PerQ2 = 0.0;
        var TaxDiv10PerQ3 = 0.0;
        var TaxDiv10PerQ4 = 0.0;
        var TaxDiv10PerQ5 = 0.0;
        var DivInc20PerQ1 = 0.0;
        var DivInc20PerQ2 = 0.0;
        var DivInc20PerQ3 = 0.0;
        var DivInc20PerQ4 = 0.0;
        var DivInc20PerQ5 = 0.0;
        var TaxDiv20PerQ1 = 0.0;
        var TaxDiv20PerQ2 = 0.0;
        var TaxDiv20PerQ3 = 0.0;
        var TaxDiv20PerQ4 = 0.0;
        var TaxDiv20PerQ5 = 0.0;
        var LottryIncQ1 = 0.0;
        var LottryIncQ2 = 0.0;
        var LottryIncQ3 = 0.0;
        var LottryIncQ4 = 0.0;
        var LottryIncQ5 = 0.0;
        var TaxLottryQ1 = 0.0;
        var TaxLottryQ2 = 0.0;
        var TaxLottryQ3 = 0.0;
        var TaxLottryQ4 = 0.0;
        var TaxLottryQ5 = 0.0;
        var H1 = 0.0;
        var H2 = 0.0;
        var H3 = 0.0;
        var H4 = 0.0;
        var H5 = 0.0;
        var Y1 = 0.0;
        var Y2 = 0.0;
        var Y3 = 0.0;
        var Y4 = 0.0;
        var Y5 = 0.0;
        var G1 = 0.0;
        var G2 = 0.0;
        var G3 = 0.0;
        var G4 = 0.0;
        var G5 = 0.0;
        var sum = 0.0;
        var Int234C = 0.0;
        var GAT = 0.0;
        var GAT2 = 0.0;
        var GAT3 = 0.0;
        var GAT4 = 0.0;
        var GAT5 = 0.0;
        var TotInc15PerQ1 = 0.0;
        var TotInc15PerQ2 = 0.0;
        var TotInc15PerQ3 = 0.0;
        var TotInc15PerQ4 = 0.0;
        var TotInc15PerQ5 = 0.0;
        var TotTax15PerQ1 = 0.0;
        var TotTax15PerQ2 = 0.0;
        var TotTax15PerQ3 = 0.0;
        var TotTax15PerQ4 = 0.0;
        var TotTax15PerQ5 = 0.0;
        var TotIncS20PerQ1 = 0.0;
        var TotIncS20PerQ2 = 0.0;
        var TotIncS20PerQ3 = 0.0;
        var TotIncS20PerQ4 = 0.0;
        var TotIncS20PerQ5 = 0.0;
        var TotTaxS20PerQ1 = 0.0;
        var TotTaxS20PerQ2 = 0.0;
        var TotTaxS20PerQ3 = 0.0;
        var TotTaxS20PerQ4 = 0.0;
        var TotTaxS20PerQ5 = 0.0;
        var TotInc30PerQ1 = 0.0;
        var TotInc30PerQ2 = 0.0;
        var TotInc30PerQ3 = 0.0;
        var TotInc30PerQ4 = 0.0;
        var TotInc30PerQ5 = 0.0;
        var TotTax30PerQ1 = 0.0;
        var TotTax30PerQ2 = 0.0;
        var TotTax30PerQ3 = 0.0;
        var TotTax30PerQ4 = 0.0;
        var TotTax30PerQ5 = 0.0;
        var TotInc20PerQ1 = 0.0;
        var TotInc20PerQ2 = 0.0;
        var TotInc20PerQ3 = 0.0;
        var TotInc20PerQ4 = 0.0;
        var TotInc20PerQ5 = 0.0;
        var TotTax20PerQ1 = 0.0;
        var TotTax20PerQ2 = 0.0;
        var TotTax20PerQ3 = 0.0;
        var TotTax20PerQ4 = 0.0;
        var TotTax20PerQ5 = 0.0;
        var TotInc10PerQ1 = 0.0;
        var TotInc10PerQ2 = 0.0;
        var TotInc10PerQ3 = 0.0;
        var TotInc10PerQ4 = 0.0;
        var TotInc10PerQ5 = 0.0;
        var TotTax10PerQ1 = 0.0;
        var TotTax10PerQ2 = 0.0;
        var TotTax10PerQ3 = 0.0;
        var TotTax10PerQ4 = 0.0;
        var TotTax10PerQ5 = 0.0;
        var TotInc12_5PerQ1 = 0.0;
        var TotInc12_5PerQ2 = 0.0;
        var TotInc12_5PerQ3 = 0.0;
        var TotInc12_5PerQ4 = 0.0;
        var TotInc12_5PerQ5 = 0.0;
        var TotTax12_5PerQ1 = 0.0;
        var TotTax12_5PerQ2 = 0.0;
        var TotTax12_5PerQ3 = 0.0;
        var TotTax12_5PerQ4 = 0.0;
        var TotTax12_5PerQ5 = 0.0;
        var status = this.jsonService.getData('PartA_GEN1.PersonalInfo.Status');
        var res = this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus');
        var xssr = 0;
        var xsr = 0;
        var xnr = 0;
        var SavingsNormal = 0.0;
        var Balexemption = 0.0;
        var normalincome = 0.0;
        var Savings10PQ1 = 0.0;
        var Savings10PQ2 = 0.0;
        var Savings10PQ3 = 0.0;
        var Savings10PQ4 = 0.0;
        var Savings10PQ5 = 0.0;
        var Savings15PQ1 = 0.0;
        var Savings15PQ2 = 0.0;
        var Savings15PQ3 = 0.0;
        var Savings15PQ4 = 0.0;
        var Savings15PQ5 = 0.0;
        var Savings20PQ1 = 0.0;
        var Savings20PQ2 = 0.0;
        var Savings20PQ3 = 0.0;
        var Savings20PQ4 = 0.0;
        var Savings20PQ5 = 0.0;
        var Savings12_5PQ1 = 0.0;
        var Savings12_5PQ2 = 0.0;
        var Savings12_5PQ3 = 0.0;
        var Savings12_5PQ4 = 0.0;
        var Savings12_5PQ5 = 0.0;
        var SavingsS20PQ1 = 0.0;
        var SavingsS20PQ2 = 0.0;
        var SavingsS20PQ3 = 0.0;
        var SavingsS20PQ4 = 0.0;
        var SavingsS20PQ5 = 0.0;
        var SavingsApprateQ1 = 0.0;
        var SavingsApprateQ2 = 0.0;
        var SavingsApprateQ3 = 0.0;
        var SavingsApprateQ4 = 0.0;
        var SavingsApprateQ5 = 0.0;
        xssr = xssr * 1;
        xsr = xsr * 1;
        xnr = xnr * 1;
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1966-04-02") >= 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1946-04-02") >= 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        var basicexemption = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          basicexemption = 250000;
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              basicexemption = 500000;
            } else if (xsr == 1) {
              basicexemption = 300000;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          basicexemption = 400000;
        }
        normalincome = Math.max(0, this.jsonService.getData('PartB_TI.TotalIncome') - this.jsonService.getData('ScheduleSI.TotSplRateInc'));
        Balexemption = basicexemption;
        SavingsNormal = Math.min(normalincome, basicexemption);
        Balexemption = Math.max(0, basicexemption - SavingsNormal);
        SavingsS20PQ1 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder20Per.DateRange.Upto15Of6'));
        Balexemption = Math.max(0, Balexemption - SavingsS20PQ1);
        SavingsS20PQ2 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder20Per.DateRange.Upto15Of9'));
        Balexemption = Math.max(0, Balexemption - SavingsS20PQ2);
        SavingsS20PQ3 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder20Per.DateRange.Up16Of9To15Of12'));
        Balexemption = Math.max(0, Balexemption - SavingsS20PQ3);
        SavingsS20PQ4 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder20Per.DateRange.Up16Of12To15Of3'));
        Balexemption = Math.max(0, Balexemption - SavingsS20PQ4);
        SavingsS20PQ5 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder20Per.DateRange.Up16Of3To31Of3'));
        Balexemption = Math.max(0, Balexemption - SavingsS20PQ5);
        SavingsApprateQ1 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Upto15Of6'));
        Balexemption = Math.max(0, Balexemption - SavingsApprateQ1);
        SavingsApprateQ2 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Upto15Of9'));
        Balexemption = Math.max(0, Balexemption - SavingsApprateQ2);
        SavingsApprateQ3 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Up16Of9To15Of12'));
        Balexemption = Math.max(0, Balexemption - SavingsApprateQ3);
        SavingsApprateQ4 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Up16Of12To15Of3'));
        Balexemption = Math.max(0, Balexemption - SavingsApprateQ4);
        SavingsApprateQ5 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Up16Of3To31Of3'));
        Balexemption = Math.max(0, Balexemption - SavingsApprateQ5);
        Savings12_5PQ1 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnder12_5Per.DateRange.Upto15Of6'));
        Balexemption = Math.max(0, Balexemption - Savings12_5PQ1);
        Savings12_5PQ2 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnder12_5Per.DateRange.Upto15Of9'));
        Balexemption = Math.max(0, Balexemption - Savings12_5PQ2);
        Savings12_5PQ3 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnder12_5Per.DateRange.Up16Of9To15Of12'));
        Balexemption = Math.max(0, Balexemption - Savings12_5PQ3);
        Savings12_5PQ4 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnder12_5Per.DateRange.Up16Of12To15Of3'));
        Balexemption = Math.max(0, Balexemption - Savings12_5PQ4);
        Savings12_5PQ5 = Math.min(Balexemption, this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnder12_5Per.DateRange.Up16Of3To31Of3'));
        Balexemption = Math.max(0, Balexemption - Savings12_5PQ5);
        var tempArr1 = this.jsonService.getData('ScheduleIT.TaxPayment');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2025-04-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2025-06-16") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                H1 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2025-06-17") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2025-09-20") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                H2 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2025-09-21") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2025-12-15") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                H3 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2025-12-16") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-03-16") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                H4 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-03-17") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-03-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                H5 += arr.Amt;
              }
            }
          }
        }
        var incQ1 = 0.0;
        var incQ2 = 0.0;
        var incQ3 = 0.0;
        var incQ4 = 0.0;
        var incQ5 = 0.0;
        var taxq1 = 0.0;
        var taxq2 = 0.0;
        var taxq3 = 0.0;
        var taxq4 = 0.0;
        var taxq5 = 0.0;
        var divinc = 0.0;
        var divincq1 = 0.0;
        var divincq2 = 0.0;
        var divincq3 = 0.0;
        var divincq4 = 0.0;
        var divincq5 = 0.0;
        divincq2 = divincq2 * 1;
        divincq3 = divincq3 * 1;
        divincq4 = divincq4 * 1;
        divincq5 = divincq5 * 1;
        var diva3inc = 0.0;
        var diva3incq1 = 0.0;
        var diva3incq2 = 0.0;
        var diva3incq3 = 0.0;
        var diva3incq4 = 0.0;
        var diva3incq5 = 0.0;
        var OS89Aincq1 = 0.0;
        var OS89Aincq2 = 0.0;
        var OS89Aincq3 = 0.0;
        var OS89Aincq4 = 0.0;
        var OS89Aincq5 = 0.0;
        OS89Aincq2 = OS89Aincq2 * 1;
        OS89Aincq3 = OS89Aincq3 * 1;
        OS89Aincq4 = OS89Aincq4 * 1;
        OS89Aincq5 = OS89Aincq5 * 1;
        var OS89Ainc = 0.0;
        var totincome = this.jsonService.getData('PartB_TI.AggregateIncome');
        var via = this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.TotalChapVIADeductions');
        var TotIncApprateQ1 = 0.0;
        var TotIncApprateQ2 = 0.0;
        var TotIncApprateQ3 = 0.0;
        var TotIncApprateQ4 = 0.0;
        var TotIncApprateQ5 = 0.0;
        var IncApprate = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Upto15Of6') + this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Up16Of3To31Of3');
        TotIncApprateQ1 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Upto15Of6');
        TotIncApprateQ2 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Upto15Of9');
        TotIncApprateQ3 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Up16Of9To15Of12');
        TotIncApprateQ4 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Up16Of12To15Of3');
        TotIncApprateQ5 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderAppRate.DateRange.Up16Of3To31Of3');
        divinc = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of6') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of3To31Of3');
        divincq1 = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of6');
        divincq2 = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of9');
        divincq3 = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of9To15Of12');
        divincq4 = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of12To15Of3');
        divincq5 = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of3To31Of3');
        diva3inc = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Upto15Of6') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of3To31Of3');
        diva3incq1 = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Upto15Of6');
        diva3incq2 = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Upto15Of9');
        diva3incq3 = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of9To15Of12');
        diva3incq4 = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of12To15Of3');
        diva3incq5 = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of3To31Of3');
        OS89Ainc = this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Upto15Of6') + this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Up16Of3To31Of3');
        OS89Aincq1 = this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Upto15Of6');
        OS89Aincq2 = this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Upto15Of9');
        OS89Aincq3 = this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Up16Of9To15Of12');
        OS89Aincq4 = this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Up16Of12To15Of3');
        OS89Aincq5 = this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Up16Of3To31Of3');
        TotInc15PerQ1 = Math.max(0, TotInc15PerQ1 - Savings15PQ1);
        TotInc15PerQ2 = Math.max(0, TotInc15PerQ2 - Savings15PQ2);
        TotInc15PerQ3 = Math.max(0, TotInc15PerQ3 - Savings15PQ3);
        TotInc15PerQ4 = Math.max(0, TotInc15PerQ4 - Savings15PQ4);
        TotInc15PerQ5 = Math.max(0, TotInc15PerQ5 - Savings15PQ5);
        TotTax15PerQ1 = Math.max(0, TotInc15PerQ1 * 15 / 100);
        TotTax15PerQ2 = Math.max(0, TotInc15PerQ2 * 15 / 100);
        TotTax15PerQ3 = Math.max(0, TotInc15PerQ3 * 15 / 100);
        TotTax15PerQ4 = Math.max(0, TotInc15PerQ4 * 15 / 100);
        TotTax15PerQ5 = Math.max(0, TotInc15PerQ5 * 15 / 100);
        TotIncS20PerQ1 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder20Per.DateRange.Upto15Of6');
        TotIncS20PerQ2 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder20Per.DateRange.Upto15Of9');
        TotIncS20PerQ3 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder20Per.DateRange.Up16Of9To15Of12');
        TotIncS20PerQ4 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder20Per.DateRange.Up16Of12To15Of3');
        TotIncS20PerQ5 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder20Per.DateRange.Up16Of3To31Of3');
        TotIncS20PerQ1 = Math.max(0, TotIncS20PerQ1 - SavingsS20PQ1);
        TotIncS20PerQ2 = Math.max(0, TotIncS20PerQ2 - SavingsS20PQ2);
        TotIncS20PerQ3 = Math.max(0, TotIncS20PerQ3 - SavingsS20PQ3);
        TotIncS20PerQ4 = Math.max(0, TotIncS20PerQ4 - SavingsS20PQ4);
        TotIncS20PerQ5 = Math.max(0, TotIncS20PerQ5 - SavingsS20PQ5);
        TotTaxS20PerQ1 = Math.max(0, TotIncS20PerQ1 * 20 / 100);
        TotTaxS20PerQ2 = Math.max(0, TotIncS20PerQ2 * 20 / 100);
        TotTaxS20PerQ3 = Math.max(0, TotIncS20PerQ3 * 20 / 100);
        TotTaxS20PerQ4 = Math.max(0, TotIncS20PerQ4 * 20 / 100);
        TotTaxS20PerQ5 = Math.max(0, TotIncS20PerQ5 * 20 / 100);
        TotInc30PerQ1 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder30Per.DateRange.Upto15Of6');
        TotInc30PerQ2 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder30Per.DateRange.Upto15Of9');
        TotInc30PerQ3 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder30Per.DateRange.Up16Of9To15Of12');
        TotInc30PerQ4 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder30Per.DateRange.Up16Of12To15Of3');
        TotInc30PerQ5 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnder30Per.DateRange.Up16Of3To31Of3');
        TotTax30PerQ1 = Math.max(0, TotInc30PerQ1 * 30 / 100);
        TotTax30PerQ2 = Math.max(0, TotInc30PerQ2 * 30 / 100);
        TotTax30PerQ3 = Math.max(0, TotInc30PerQ3 * 30 / 100);
        TotTax30PerQ4 = Math.max(0, TotInc30PerQ4 * 30 / 100);
        TotTax30PerQ5 = Math.max(0, TotInc30PerQ5 * 30 / 100);
        TotInc20PerQ1 = Math.max(0, TotInc20PerQ1 - Savings20PQ1);
        TotInc20PerQ2 = Math.max(0, TotInc20PerQ2 - Savings20PQ2);
        TotInc20PerQ3 = Math.max(0, TotInc20PerQ3 - Savings20PQ3);
        TotInc20PerQ4 = Math.max(0, TotInc20PerQ4 - Savings20PQ4);
        TotInc20PerQ5 = Math.max(0, TotInc20PerQ5 - Savings20PQ5);
        TotTax20PerQ1 = Math.max(0, TotInc20PerQ1 * 20 / 100);
        TotTax20PerQ2 = Math.max(0, TotInc20PerQ2 * 20 / 100);
        TotTax20PerQ3 = Math.max(0, TotInc20PerQ3 * 20 / 100);
        TotTax20PerQ4 = Math.max(0, TotInc20PerQ4 * 20 / 100);
        TotTax20PerQ5 = Math.max(0, TotInc20PerQ5 * 20 / 100);
        TotInc12_5PerQ1 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnder12_5Per.DateRange.Upto15Of6');
        TotInc12_5PerQ2 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnder12_5Per.DateRange.Upto15Of9');
        TotInc12_5PerQ3 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnder12_5Per.DateRange.Up16Of9To15Of12');
        TotInc12_5PerQ4 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnder12_5Per.DateRange.Up16Of12To15Of3');
        TotInc12_5PerQ5 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnder12_5Per.DateRange.Up16Of3To31Of3');
        var Inc_SI_2A = 0.0;
        var tempArr2 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var arrysi = tempElem2;
            if (arrysi.SecCode == "2A") {
              if (this.jsonService.checkProperty(arrysi, "ScheduleSI_TE9")) {
                Inc_SI_2A += arrysi.ScheduleSI_TE9;
              }
            }
          }
        }
        var Inc_SI_pti12_5Per2A = 0.0;
        var tempArr3 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr3 != undefined) {
          for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
            var tempElem3 = tempArr3[itQ3];
            var arrysi = tempElem3;
            if (arrysi.SecCode == "PTI_LTCG12_5P112A") {
              if (this.jsonService.checkProperty(arrysi, "ScheduleSI_TE9")) {
                Inc_SI_pti12_5Per2A += arrysi.ScheduleSI_TE9;
              }
            }
          }
        }
        var Inc_SI_2ABE = 0.0;
        var Inc_SI_pti10Per2A = 0.0; // Need to follow excel development formula
        var Inc_SI_5ADiiip = 0.0;
        var tempArr4 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr4 != undefined) {
          for (let itQ4 = 0; itQ4 < tempArr4.length; itQ4++) {
            var tempElem4 = tempArr4[itQ4];
            var arrysi = tempElem4;
            if (arrysi.SecCode == "5ADiiiP") {
              if (this.jsonService.checkProperty(arrysi, "ScheduleSI_TE9")) {
                Inc_SI_5ADiiip += arrysi.ScheduleSI_TE9;
              }
            }
          }
        }
        var Inc_SI_5ADiiipBE = 0.0;
        var Incbenefit12_5 = 0.0;
        TotInc12_5PerQ1 = Math.max(0, TotInc12_5PerQ1 - Savings12_5PQ1);
        TotInc12_5PerQ2 = Math.max(0, TotInc12_5PerQ2 - Savings12_5PQ2);
        TotInc12_5PerQ3 = Math.max(0, TotInc12_5PerQ3 - Savings12_5PQ3);
        TotInc12_5PerQ4 = Math.max(0, TotInc12_5PerQ4 - Savings12_5PQ4);
        TotInc12_5PerQ5 = Math.max(0, TotInc12_5PerQ5 - Savings12_5PQ5);
        var Incbenefit112 = 0.0;
        Incbenefit112 = Math.min(Inc_SI_pti12_5Per2A + Inc_SI_2A, 125000);
        var Incbenefit115 = 0.0;
        Incbenefit115 = Math.min(Inc_SI_5ADiiip, 125000);
        Incbenefit12_5 = Incbenefit112 + Incbenefit115;
        TotTax12_5PerQ1 = Math.max(0, TotInc12_5PerQ1 - Incbenefit12_5) * 12.5 / 100;
        TotTax12_5PerQ2 = Math.max(0, TotInc12_5PerQ2 - Math.max(0, Incbenefit12_5 - TotInc12_5PerQ1)) * 12.5 / 100;
        TotTax12_5PerQ3 = Math.max(0, TotInc12_5PerQ3 - Math.max(0, Incbenefit12_5 - TotInc12_5PerQ1 - TotInc12_5PerQ2)) * 12.5 / 100;
        TotTax12_5PerQ4 = Math.max(0, TotInc12_5PerQ4 - Math.max(0, Incbenefit12_5 - TotInc12_5PerQ1 - TotInc12_5PerQ2 - TotInc12_5PerQ3)) * 12.5 / 100;
        TotTax12_5PerQ5 = Math.max(0, TotInc12_5PerQ5 - Math.max(0, Incbenefit12_5 - TotInc12_5PerQ1 - TotInc12_5PerQ2 - TotInc12_5PerQ3 - TotInc12_5PerQ4)) * 12.5 / 100;
        var Incbenefit = 0.0;
        DivInc10PerQ1 = this.jsonService.getData('ScheduleOS.DividendIncUs115AC.DateRange.Upto15Of6') + this.jsonService.getData('ScheduleOS.DividendIncUs115ACA.DateRange.Upto15Of6') + this.jsonService.getData('ScheduleOS.DividendIncUs115A1aA.DateRange.Upto15Of6');
        DivInc10PerQ2 = this.jsonService.getData('ScheduleOS.DividendIncUs115AC.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115ACA.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115A1aA.DateRange.Upto15Of9');
        DivInc10PerQ3 = this.jsonService.getData('ScheduleOS.DividendIncUs115AC.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115ACA.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115A1aA.DateRange.Up16Of9To15Of12');
        DivInc10PerQ4 = this.jsonService.getData('ScheduleOS.DividendIncUs115AC.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115ACA.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115A1aA.DateRange.Up16Of12To15Of3');
        DivInc10PerQ5 = this.jsonService.getData('ScheduleOS.DividendIncUs115AC.DateRange.Up16Of3To31Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115ACA.DateRange.Up16Of3To31Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115A1aA.DateRange.Up16Of3To31Of3');
        TaxDiv10PerQ1 = Math.max(0, DivInc10PerQ1 * 10 / 100);
        TaxDiv10PerQ2 = Math.max(0, DivInc10PerQ2 * 10 / 100);
        TaxDiv10PerQ3 = Math.max(0, DivInc10PerQ3 * 10 / 100);
        TaxDiv10PerQ4 = Math.max(0, DivInc10PerQ4 * 10 / 100);
        TaxDiv10PerQ5 = Math.max(0, DivInc10PerQ5 * 10 / 100);
        DivInc20PerQ1 = this.jsonService.getData('ScheduleOS.DividendIncUs115A1ai.DateRange.Upto15Of6') + this.jsonService.getData('ScheduleOS.DividendIncUs115AD1i.DateRange.Upto15Of6');
        DivInc20PerQ2 = this.jsonService.getData('ScheduleOS.DividendIncUs115A1ai.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115AD1i.DateRange.Upto15Of9');
        DivInc20PerQ3 = this.jsonService.getData('ScheduleOS.DividendIncUs115A1ai.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115AD1i.DateRange.Up16Of9To15Of12');
        DivInc20PerQ4 = this.jsonService.getData('ScheduleOS.DividendIncUs115A1ai.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115AD1i.DateRange.Up16Of12To15Of3');
        DivInc20PerQ5 = this.jsonService.getData('ScheduleOS.DividendIncUs115A1ai.DateRange.Up16Of3To31Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115AD1i.DateRange.Up16Of3To31Of3');
        TaxDiv20PerQ1 = Math.max(0, DivInc20PerQ1 * 20 / 100);
        TaxDiv20PerQ2 = Math.max(0, DivInc20PerQ2 * 20 / 100);
        TaxDiv20PerQ3 = Math.max(0, DivInc20PerQ3 * 20 / 100);
        TaxDiv20PerQ4 = Math.max(0, DivInc20PerQ4 * 20 / 100);
        TaxDiv20PerQ5 = Math.max(0, DivInc20PerQ5 * 20 / 100);
        LottryIncQ1 = this.jsonService.getData('ScheduleOS.IncFrmLottery.DateRange.Upto15Of6');
        LottryIncQ2 = this.jsonService.getData('ScheduleOS.IncFrmLottery.DateRange.Upto15Of9');
        LottryIncQ3 = this.jsonService.getData('ScheduleOS.IncFrmLottery.DateRange.Up16Of9To15Of12');
        LottryIncQ4 = this.jsonService.getData('ScheduleOS.IncFrmLottery.DateRange.Up16Of12To15Of3');
        LottryIncQ5 = this.jsonService.getData('ScheduleOS.IncFrmLottery.DateRange.Up16Of3To31Of3');
        TaxLottryQ1 = Math.max(0, LottryIncQ1 * 30 / 100);
        TaxLottryQ2 = Math.max(0, LottryIncQ2 * 30 / 100);
        TaxLottryQ3 = Math.max(0, LottryIncQ3 * 30 / 100);
        TaxLottryQ4 = Math.max(0, LottryIncQ4 * 30 / 100);
        TaxLottryQ5 = Math.max(0, LottryIncQ5 * 30 / 100);
        var StcgdtaaIncQ1 = 0.0;
        var StcgdtaaIncQ2 = 0.0;
        var StcgdtaaIncQ3 = 0.0;
        var StcgdtaaIncQ4 = 0.0;
        var StcgdtaaIncQ5 = 0.0;
        var LtcgdtaaIncQ1 = 0.0;
        var LtcgdtaaIncQ2 = 0.0;
        var LtcgdtaaIncQ3 = 0.0;
        var LtcgdtaaIncQ4 = 0.0;
        var LtcgdtaaIncQ5 = 0.0;
        var osdtaaIncQ1 = 0.0;
        var osdtaaIncQ2 = 0.0;
        var osdtaaIncQ3 = 0.0;
        var osdtaaIncQ4 = 0.0;
        var osdtaaIncQ5 = 0.0;
        var DTAASTCGTaxQ1 = 0.0;
        var DTAASTCGTaxQ2 = 0.0;
        var DTAASTCGTaxQ3 = 0.0;
        var DTAASTCGTaxQ4 = 0.0;
        var DTAASTCGTaxQ5 = 0.0;
        var DTAALTCGTaxQ1 = 0.0;
        var DTAALTCGTaxQ2 = 0.0;
        var DTAALTCGTaxQ3 = 0.0;
        var DTAALTCGTaxQ4 = 0.0;
        var DTAALTCGTaxQ5 = 0.0;
        var DTAAOSTaxQ1 = 0.0;
        var DTAAOSTaxQ2 = 0.0;
        var DTAAOSTaxQ3 = 0.0;
        var DTAAOSTaxQ4 = 0.0;
        var DTAAOSTaxQ5 = 0.0;
        StcgdtaaIncQ1 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderDTAARate.DateRange.Upto15Of6');
        StcgdtaaIncQ2 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderDTAARate.DateRange.Upto15Of9');
        StcgdtaaIncQ3 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderDTAARate.DateRange.Up16Of9To15Of12');
        StcgdtaaIncQ4 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderDTAARate.DateRange.Up16Of12To15Of3');
        StcgdtaaIncQ5 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.ShortTermUnderDTAARate.DateRange.Up16Of3To31Of3');
        var TotIncStcgdtaa = StcgdtaaIncQ1 + StcgdtaaIncQ2 + StcgdtaaIncQ3 + StcgdtaaIncQ4 + StcgdtaaIncQ5;
        LtcgdtaaIncQ1 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnderDTAARate.DateRange.Upto15Of6');
        LtcgdtaaIncQ2 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnderDTAARate.DateRange.Upto15Of9');
        LtcgdtaaIncQ3 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnderDTAARate.DateRange.Up16Of9To15Of12');
        LtcgdtaaIncQ4 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnderDTAARate.DateRange.Up16Of9To15Of12');
        LtcgdtaaIncQ5 = this.jsonService.getData('ScheduleCGFor23.AccruOrRecOfCG.LongTermUnderDTAARate.DateRange.Up16Of3To31Of3');
        var TotIncLtcgdtaa = LtcgdtaaIncQ1 + LtcgdtaaIncQ2 + LtcgdtaaIncQ3 + LtcgdtaaIncQ4 + LtcgdtaaIncQ5;
        osdtaaIncQ1 = this.jsonService.getData('ScheduleOS.DividendDTAA.DateRange.Upto15Of6');
        osdtaaIncQ2 = this.jsonService.getData('ScheduleOS.DividendDTAA.DateRange.Upto15Of9');
        osdtaaIncQ3 = this.jsonService.getData('ScheduleOS.DividendDTAA.DateRange.Up16Of9To15Of12');
        osdtaaIncQ4 = this.jsonService.getData('ScheduleOS.DividendDTAA.DateRange.Up16Of12To15Of3');
        osdtaaIncQ5 = this.jsonService.getData('ScheduleOS.DividendDTAA.DateRange.Up16Of3To31Of3');
        var TotIncOSdtaa = osdtaaIncQ1 + osdtaaIncQ2 + osdtaaIncQ3 + osdtaaIncQ4 + osdtaaIncQ5;
        var sumsi1 = 0.0;
        var SIStcgdtaaTax = 0.0;
        var tempArr5 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr5 != undefined) {
          for (let itQ5 = 0; itQ5 < tempArr5.length; itQ5++) {
            var tempElem5 = tempArr5[itQ5];
            var arrysi = tempElem5;
            if (arrysi.SecCode == "DTAASTCG") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                sumsi1 += arrysi.SplRateIncTax;
              }
            }
          }
        }
        SIStcgdtaaTax = sumsi1;
        var sumsi2 = 0.0;
        var SILtcgdtaaTax = 0.0;
        var tempArr6 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr6 != undefined) {
          for (let itQ6 = 0; itQ6 < tempArr6.length; itQ6++) {
            var tempElem6 = tempArr6[itQ6];
            var arrysi = tempElem6;
            if (arrysi.SecCode == "DTAALTCG") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                sumsi2 += arrysi.SplRateIncTax;
              }
            }
          }
        }
        SILtcgdtaaTax = sumsi2;
        var sumsi3 = 0.0;
        var SIOSdtaaTax = 0.0;
        var tempArr7 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr7 != undefined) {
          for (let itQ7 = 0; itQ7 < tempArr7.length; itQ7++) {
            var tempElem7 = tempArr7[itQ7];
            var arrysi = tempElem7;
            if (arrysi.SecCode == "DTAAOS") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                sumsi3 += arrysi.SplRateIncTax;
              }
            }
          }
        }
        SIOSdtaaTax = sumsi3;
        if (TotIncStcgdtaa != 0) {
          DTAASTCGTaxQ1 = Math.max(0, StcgdtaaIncQ1 / TotIncStcgdtaa * SIStcgdtaaTax);
          DTAASTCGTaxQ2 = Math.max(0, StcgdtaaIncQ2 / TotIncStcgdtaa * SIStcgdtaaTax);
          DTAASTCGTaxQ3 = Math.max(0, StcgdtaaIncQ3 / TotIncStcgdtaa * SIStcgdtaaTax);
          DTAASTCGTaxQ4 = Math.max(0, StcgdtaaIncQ3 / TotIncStcgdtaa * SIStcgdtaaTax);
          DTAASTCGTaxQ5 = Math.max(0, StcgdtaaIncQ3 / TotIncStcgdtaa * SIStcgdtaaTax);
        }
        if (TotIncLtcgdtaa != 0) {
          DTAALTCGTaxQ1 = Math.max(0, LtcgdtaaIncQ1 / TotIncLtcgdtaa * SILtcgdtaaTax);
          DTAALTCGTaxQ2 = Math.max(0, LtcgdtaaIncQ2 / TotIncLtcgdtaa * SILtcgdtaaTax);
          DTAALTCGTaxQ3 = Math.max(0, LtcgdtaaIncQ3 / TotIncLtcgdtaa * SILtcgdtaaTax);
          DTAALTCGTaxQ4 = Math.max(0, LtcgdtaaIncQ3 / TotIncLtcgdtaa * SILtcgdtaaTax);
          DTAALTCGTaxQ5 = Math.max(0, LtcgdtaaIncQ3 / TotIncLtcgdtaa * SILtcgdtaaTax);
        }
        if (TotIncOSdtaa != 0) {
          DTAAOSTaxQ1 = Math.max(0, osdtaaIncQ1 / TotIncOSdtaa * SIOSdtaaTax);
          DTAAOSTaxQ2 = Math.max(0, osdtaaIncQ2 / TotIncOSdtaa * SIOSdtaaTax);
          DTAAOSTaxQ3 = Math.max(0, osdtaaIncQ3 / TotIncOSdtaa * SIOSdtaaTax);
          DTAAOSTaxQ4 = Math.max(0, osdtaaIncQ4 / TotIncOSdtaa * SIOSdtaaTax);
          DTAAOSTaxQ5 = Math.max(0, osdtaaIncQ5 / TotIncOSdtaa * SIOSdtaaTax);
        }
        incQ1 = Math.min(totincome, divincq1 + OS89Aincq1 + TotIncApprateQ1 + diva3incq1) + Math.max(0, totincome - divinc - diva3inc - OS89Ainc - IncApprate);
        incQ2 = Math.min(totincome - Math.max(divincq1 + OS89Aincq1 + TotIncApprateQ1 + diva3incq1 - via, 0), divincq2 + diva3incq2 + OS89Aincq2 + TotIncApprateQ2) + incQ1;
        incQ3 = Math.min(totincome - Math.max(divincq1 + divincq2 + diva3incq1 + diva3incq2 + OS89Aincq1 + OS89Aincq2 + TotIncApprateQ1 + TotIncApprateQ2 - via, 0), divincq3 + diva3incq3 + OS89Aincq3 + TotIncApprateQ3) + incQ2;
        incQ4 = Math.min(totincome - Math.max(divincq1 + divincq2 + divincq3 + diva3incq1 + diva3incq2 + diva3incq3 + OS89Aincq1 + OS89Aincq2 + OS89Aincq3 + TotIncApprateQ1 + TotIncApprateQ2 + TotIncApprateQ3 - via, 0), divincq4 + diva3incq4 + OS89Aincq4 + TotIncApprateQ4) + incQ3;
        incQ5 = Math.min(totincome - Math.max(divincq1 + divincq2 + divincq3 + divincq4 + diva3incq1 + diva3incq2 + diva3incq3 + diva3incq4 + OS89Aincq1 + OS89Aincq2 + OS89Aincq3 + OS89Aincq4 + TotIncApprateQ1 + TotIncApprateQ2 + TotIncApprateQ3 + TotIncApprateQ4 - via, 0), divincq5 + diva3incq5 + OS89Aincq5 + TotIncApprateQ5) + incQ4;
        var txn = 0.0;
        var aggregateInc = incQ1;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        var TaxSI = 0.0;
        var SCRatio = 0.0;
        if (this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnRebate') != 0) {
          SCRatio = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TotalSurcharge') / this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnRebate');
        }
        var excessTax12_5 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.TotalExcessTax');
        var excess20 = 0.0;
        var excess12_5 = 0.0;
        var tempArr8 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr8 != undefined) {
          for (let itQ8 = 0; itQ8 < tempArr8.length; itQ8++) {
            var tempElem8 = tempArr8[itQ8];
            var arrSI = tempElem8;
            if (arrSI.SecCode == "21" && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(arrSI.ScheduleSI_TE9 * 12.5 / 100, 0) > 0) {
              if (this.jsonService.checkProperty(arrSI, "ScheduleSI_TE9")) {
                excess12_5 = Math.min(itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(arrSI.ScheduleSI_TE9 * 12.5 / 100, 0), excessTax12_5);
              }
            }
          }
        }
        TaxSI = this.jsonService.getData('ScheduleSI.TotSplRateIncTax');
        var TotTaxS20Per = TotTaxS20PerQ1 + TotTaxS20PerQ2 + TotTaxS20PerQ3 + TotTaxS20PerQ4 + TotTaxS20PerQ5;
        var TotTax30Per = TotTax30PerQ1 + TotTax30PerQ2 + TotTax30PerQ3 + TotTax30PerQ4 + TotTax30PerQ5;
        var TotTax12_5Per = Math.max(0, TotTax12_5PerQ1 + TotTax12_5PerQ2 + TotTax12_5PerQ3 + TotTax12_5PerQ4 + TotTax12_5PerQ5 - excess12_5);
        var TaxLottry = TaxLottryQ1 + TaxLottryQ2 + TaxLottryQ3 + TaxLottryQ4 + TaxLottryQ5;
        var TotalTaxDiv10 = TaxDiv10PerQ1 + TaxDiv10PerQ2 + TaxDiv10PerQ3 + TaxDiv10PerQ4 + TaxDiv10PerQ5;
        var TotalTaxDiv20 = TaxDiv20PerQ1 + TaxDiv20PerQ2 + TaxDiv20PerQ3 + TaxDiv20PerQ4 + TaxDiv20PerQ5;
        var DTAASTCGTax = DTAASTCGTaxQ1 + DTAASTCGTaxQ2 + DTAASTCGTaxQ3 + DTAASTCGTaxQ4 + DTAASTCGTaxQ5;
        var DTAALTCGTax = DTAALTCGTaxQ1 + DTAALTCGTaxQ2 + DTAALTCGTaxQ3 + DTAALTCGTaxQ4 + DTAALTCGTaxQ5;
        var DTAAOSTax = DTAAOSTaxQ1 + DTAAOSTaxQ2 + DTAAOSTaxQ3 + DTAAOSTaxQ4 + DTAAOSTaxQ5;
        TaxSI = Math.max(0, TaxSI - (TotTax30Per + TotTax12_5Per + TaxLottry + DTAASTCGTax + DTAALTCGTax + DTAAOSTax + TotalTaxDiv10 + TotalTaxDiv20 + TotTaxS20Per));
        taxq1 = txn + TaxSI + TotTax15PerQ1 + TotTaxS20PerQ1 + TotTax30PerQ1 + Math.max(0, TotTax20PerQ1 - excess20) + TotTax10PerQ1 + Math.max(0, TotTax12_5PerQ1 - excess12_5) + TaxDiv10PerQ1 + TaxDiv20PerQ1 + TaxLottryQ1 + DTAASTCGTaxQ1 + DTAALTCGTaxQ1 + DTAAOSTaxQ1 - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.RebateOnAgriInc');
        var SCQ1 = taxq1 * SCRatio;
        taxq1 = taxq1 + SCQ1;
        taxq1 = Math.max(0, taxq1 - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.Rebate87A'));
        taxq1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq1 * 1.04, 0);
        GAT = taxq1 - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TDS') - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TCS') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.CreditUS115JD') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.TotTaxRelief');
        G1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT * 15 / 100, 0);
        var val1 = (G1 - H1) % 100;
        sum = G1 - H1 - val1;
        Y1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum * 3 / 100, 0);
        if (H1 >= itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT * 12 / 100, 0)) {
          Y1 = 0;
        }
        Y1 = Math.max(0, Y1);
        aggregateInc = incQ2;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        taxq2 = txn + TaxSI + TotTax15PerQ1 + TotTax15PerQ2 + TotTaxS20PerQ1 + TotTaxS20PerQ2 + TotTax30PerQ1 + TotTax30PerQ2 + Math.max(0, TotTax20PerQ1 + TotTax20PerQ2 - excess20) + TotTax10PerQ1 + TotTax10PerQ2 + Math.max(0, TotTax12_5PerQ1 + TotTax12_5PerQ2 - excess12_5) + TaxDiv10PerQ1 + TaxDiv10PerQ2 + TaxDiv20PerQ1 + TaxDiv20PerQ2 + TaxLottryQ1 + TaxLottryQ2 + DTAASTCGTaxQ1 + DTAASTCGTaxQ2 + DTAALTCGTaxQ1 + DTAALTCGTaxQ2 + DTAAOSTaxQ1 + DTAAOSTaxQ2 - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.RebateOnAgriInc');
        var SCQ2 = taxq2 * SCRatio;
        taxq2 = taxq2 + SCQ2;
        taxq2 = Math.max(0, taxq2 - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.Rebate87A'));
        taxq2 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq2 * 1.04, 0);
        GAT2 = taxq2 - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TDS') - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TCS') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.CreditUS115JD') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.TotTaxRelief');
        G2 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT2 * 45 / 100, 0);
        var val2 = (G2 - H1 - H2) % 100;
        sum = G2 - H1 - H2 - val2;
        Y2 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum * 3 / 100, 0);
        if (H1 + H2 >= itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT2 * 36 / 100, 0)) {
          Y2 = 0;
        }
        Y2 = Math.max(0, Y2);
        aggregateInc = incQ3;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        taxq3 = txn + TaxSI + TotTax15PerQ1 + TotTax15PerQ2 + TotTax15PerQ3 + TotTaxS20PerQ1 + TotTaxS20PerQ2 + TotTaxS20PerQ3 + TotTax30PerQ1 + TotTax30PerQ2 + TotTax30PerQ3 + Math.max(0, TotTax20PerQ1 + TotTax20PerQ2 + TotTax20PerQ3 - excess20) + TotTax10PerQ1 + TotTax10PerQ2 + TotTax10PerQ3 + Math.max(0, TotTax12_5PerQ1 + TotTax12_5PerQ2 + TotTax12_5PerQ3 - excess12_5) + TaxDiv10PerQ1 + TaxDiv10PerQ2 + TaxDiv10PerQ3 + TaxDiv20PerQ1 + TaxDiv20PerQ2 + TaxDiv20PerQ3 + TaxLottryQ1 + TaxLottryQ2 + TaxLottryQ3 + DTAASTCGTaxQ1 + DTAASTCGTaxQ2 + DTAASTCGTaxQ3 + DTAALTCGTaxQ1 + DTAALTCGTaxQ2 + DTAALTCGTaxQ3 + DTAAOSTaxQ1 + DTAAOSTaxQ2 + DTAAOSTaxQ3 - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.RebateOnAgriInc');
        var SCQ3 = taxq3 * SCRatio;
        taxq3 = taxq3 + SCQ3;
        taxq3 = Math.max(0, taxq3 - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.Rebate87A'));
        taxq3 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq3 * 1.04, 0);
        GAT3 = taxq3 - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TDS') - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TCS') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.CreditUS115JD') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.TotTaxRelief');
        G3 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT3 * 75 / 100, 0);
        var val3 = (G3 - H1 - H2 - H3) % 100;
        sum = G3 - H1 - H2 - H3 - val3;
        Y3 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum * 3 / 100, 0);
        Y3 = Math.max(0, Y3);
        aggregateInc = incQ4;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        taxq4 = txn + TaxSI + TotTax15PerQ1 + TotTax15PerQ2 + TotTax15PerQ3 + TotTax15PerQ4 + TotTaxS20PerQ1 + TotTaxS20PerQ2 + TotTaxS20PerQ3 + TotTaxS20PerQ4 + TotTax30PerQ1 + TotTax30PerQ2 + TotTax30PerQ3 + TotTax30PerQ4 + Math.max(0, TotTax20PerQ1 + TotTax20PerQ2 + TotTax20PerQ3 + TotTax20PerQ4 - excess20) + TotTax10PerQ1 + TotTax10PerQ2 + TotTax10PerQ3 + TotTax10PerQ4 + Math.max(0, TotTax12_5PerQ1 + TotTax12_5PerQ2 + TotTax12_5PerQ3 + TotTax12_5PerQ4 - excess12_5) + TaxDiv10PerQ1 + TaxDiv10PerQ2 + TaxDiv10PerQ3 + TaxDiv10PerQ4 + TaxDiv20PerQ1 + TaxDiv20PerQ2 + TaxDiv20PerQ3 + TaxDiv20PerQ4 + TaxLottryQ1 + TaxLottryQ2 + TaxLottryQ3 + TaxLottryQ4 + DTAASTCGTaxQ1 + DTAASTCGTaxQ2 + DTAASTCGTaxQ3 + DTAASTCGTaxQ4 + DTAALTCGTaxQ1 + DTAALTCGTaxQ2 + DTAALTCGTaxQ3 + DTAALTCGTaxQ4 + DTAAOSTaxQ1 + DTAAOSTaxQ2 + DTAAOSTaxQ3 + DTAAOSTaxQ4 - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.RebateOnAgriInc');
        var SCQ4 = taxq4 * SCRatio;
        taxq4 = taxq4 + SCQ4;
        taxq4 = Math.max(0, taxq4 - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.Rebate87A'));
        taxq4 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq4 * 1.04, 0);
        GAT4 = taxq4 - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TDS') - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TCS') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.CreditUS115JD') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.TotTaxRelief');
        G4 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT4 * 100 / 100, 0);
        var val4 = (G4 - H1 - H2 - H3 - H4) % 100;
        sum = G4 - H1 - H2 - H3 - H4 - val4;
        Y4 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum * 1 / 100, 0);
        Y4 = Math.max(0, Y4);
        aggregateInc = incQ5;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        taxq5 = txn + TaxSI + TotTax15PerQ1 + TotTax15PerQ2 + TotTax15PerQ3 + TotTax15PerQ4 + TotTax15PerQ5 + TotTaxS20PerQ1 + TotTaxS20PerQ2 + TotTaxS20PerQ3 + TotTaxS20PerQ4 + TotTaxS20PerQ5 + TotTax30PerQ1 + TotTax30PerQ2 + TotTax30PerQ3 + TotTax30PerQ4 + TotTax30PerQ5 + Math.max(0, TotTax20PerQ1 + TotTax20PerQ2 + TotTax20PerQ3 + TotTax20PerQ4 + TotTax20PerQ5 - excess20) + TotTax10PerQ1 + TotTax10PerQ2 + TotTax10PerQ3 + TotTax10PerQ4 + TotTax10PerQ5 + Math.max(0, TotTax12_5PerQ1 + TotTax12_5PerQ2 + TotTax12_5PerQ3 + TotTax12_5PerQ4 + TotTax12_5PerQ5 - excess12_5) + TaxDiv10PerQ1 + TaxDiv10PerQ2 + TaxDiv10PerQ3 + TaxDiv10PerQ4 + TaxDiv10PerQ5 + TaxDiv20PerQ1 + TaxDiv20PerQ2 + TaxDiv20PerQ3 + TaxDiv20PerQ4 + TaxDiv20PerQ5 + TaxLottryQ1 + TaxLottryQ2 + TaxLottryQ3 + TaxLottryQ4 + TaxLottryQ5 + DTAASTCGTaxQ1 + DTAASTCGTaxQ2 + DTAASTCGTaxQ3 + DTAASTCGTaxQ4 + DTAASTCGTaxQ5 + DTAALTCGTaxQ1 + DTAALTCGTaxQ2 + DTAALTCGTaxQ3 + DTAALTCGTaxQ4 + DTAALTCGTaxQ5 + DTAAOSTaxQ1 + DTAAOSTaxQ2 + DTAAOSTaxQ3 + DTAAOSTaxQ4 + DTAAOSTaxQ5 - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.RebateOnAgriInc');
        var SCQ5 = taxq5 * SCRatio;
        taxq5 = taxq5 + SCQ5;
        taxq5 = Math.max(0, taxq5 - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.Rebate87A'));
        taxq5 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq5 * 1.04, 0);
        GAT5 = taxq5 - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TDS') - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TCS') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.CreditUS115JD') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.TotTaxRelief');
        G5 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT5 * 100 / 100, 0);
        G5 = G5 - G4;
        if (G4 - H1 - H2 - H3 - H4 - val4 < 0) {
          var val5 = (G5 - H5 + G4 - H1 - H2 - H3 - H4) % 100;
          sum = G5 - H5 + G4 - H1 - H2 - H3 - H4 - val5;
        } else {
          var val5 = (G5 - H5) % 100;
          sum = G5 - H5 - val5;
        }
        Y5 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum * 1 / 100, 0);
        Y5 = Math.max(0, Y5);
        Int234C = Y1 + Y2 + Y3 + Y4 + Y5;
        var status = this.jsonService.getData('PartA_GEN1.PersonalInfo.Status');
        if (xnr == 0 && res == "RES" && status == "I") {
          Int234C = 0;
        }
        if ((xsr == 1 || xssr == 1) && res == "RES" && status == "I") {
          Int234C = 0;
        }
        var SysCalculatedNetTaxLiability = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.NetTaxLiability');
        var NetReducedTax = Math.max(0, SysCalculatedNetTaxLiability - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TDS') - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TCS'));
        if (NetReducedTax < 10000) {
          Int234C = 0;
        }
        //fmt.Println("\n d2 Int234C  :",Int234C)
        var out = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(Int234C, 0);
        if (this.jsonService.globalVariables.get("234CUpdated")) {
          if (out != this.jsonService.globalVariables.get("234C")) {
            this.jsonService.globalVariables.set("234CUpdated", false);
            this.jsonService.globalVariables.set("234C", out);
            return out;
          } else {
            return;
          }
        }
        this.jsonService.globalVariables.set("234C", out);
        return out;
      }