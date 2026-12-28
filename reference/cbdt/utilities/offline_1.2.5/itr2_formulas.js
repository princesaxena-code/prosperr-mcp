({
"PartA_GEN1.FilingStatus.AmtSeventhProvisio139i": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.SeventhProvisio139') == "N" || this.jsonService.getData('PartA_GEN1.FilingStatus.DepAmtAggAmtExcd1CrPrYrFlg') == "N") {
          return 0.0;
        }
      },
"PartA_GEN1.FilingStatus.AmtSeventhProvisio139ii": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.SeventhProvisio139') == "N" || this.jsonService.getData('PartA_GEN1.FilingStatus.IncrExpAggAmt2LkTrvFrgnCntryFlg') == "N") {
          return 0.0;
        }
      },
"PartA_GEN1.FilingStatus.AmtSeventhProvisio139iii": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.SeventhProvisio139') == "N" || this.jsonService.getData('PartA_GEN1.FilingStatus.IncrExpAggAmt1LkElctrctyPrYrFlg') == "N") {
          return 0.0;
        }
      },
"PartA_GEN1.FilingStatus.BenefitUs115HFlg": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') != "I" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
          return "N";
        }
      },
"PartA_GEN1.FilingStatus.ItrFilingDueDate": elem => {
        var str = "";
        str = "2026-07-31";
        return str;
      },
"PartA_GEN1.FilingStatus.OptOutNewTaxRegime": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.CountryCode') != "91" || this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.StateCode') == "99") {
          this.jsonService.setData("PartA_GEN1.PersonalInfo.Address.PinCode", "");
        } else if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.CountryCode') == "91" || this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.StateCode') != "99") {
          this.jsonService.setData("PartA_GEN1.PersonalInfo.Address.ZipCode", "");
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') == 12) {
          this.jsonService.setData("PartA_GEN1.FilingStatus.OptOutNewTaxRegime", "N");
          this.jsonService.setJsonDataByKey("PartA_GEN1.FilingStatus.OptOutNewTaxRegime", "N");
          return "N";
        }
      },
"PartA_GEN1.FilingStatus.OrigRetFiledDate": elem => {
        var section = parseFloat(this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec'));
        switch (section) {
          case 17:
          case 18:
          case 19:
          case 21:
            break;
          default:
            return "";
        }
      },
"PartA_GEN1.FilingStatus.PortugeseCC5A": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") {
          return "N";
        }
      },
"PartA_GEN1.FilingStatus.ReceiptNo": elem => {
        var section = parseFloat(this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec'));
        switch (section) {
          case 17:
          case 18:
          case 19:
          case 21:
            break;
          default:
            return "";
        }
      },
"PartA_GEN1.FilingStatus.SeventhProvisio139": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') == 21) {
          return "N";
        }
      },
"PartA_GEN1.PersonalInfo.AadhaarCardNo": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") {
          return "";
        }
      },
"PartA_GEN1.PersonalInfo.Address.CountryCode": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.StateCode') != "99") {
          return "91";
        } else {
          if (elem.value == "91") {
            return "Select";
          }
        }
      },
"PartA_GEN1.PersonalInfo.Address.CountryCodeMobile": elem => {
        if (parseFloat(elem.value) == 0) {
          return "";
        }
      },
"PartA_GEN1.PersonalInfo.Address.CountryCodeMobileNoSec": elem => {
        if (parseFloat(elem.value) == 0) {
          return "";
        }
      },
"PartA_GEN1.PersonalInfo.Address.PinCode": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.ZipCode') != "") {
          return "";
        }
      },
"PartA_GEN1.PersonalInfo.Address.StateCode": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.PinCode'));
        } else if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.ZipCode') != "") {
          return "99";
        }
      },
"PartA_GEN1.PersonalInfo.AlternateAddress.CityOrTownOrDistrict": elem => {
        var val = this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.CityOrTownOrDistrict');
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.SecondaryAdd') == "Y") {
          return val;
        }
      },
"PartA_GEN1.PersonalInfo.AlternateAddress.LocalityOrArea": elem => {
        var val = this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.LocalityOrArea');
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.SecondaryAdd') == "Y") {
          return val;
        }
      },
"PartA_GEN1.PersonalInfo.AlternateAddress.PinCode": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.AlternateAddress.ZipCode') !== "") {
          return "";
        }
        var val = this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.PinCode');
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.SecondaryAdd') == "Y") {
          return val;
        }
        if (parseFloat(elem.value) == 0) {
          return "";
        }
      },
"PartA_GEN1.PersonalInfo.AlternateAddress.ResidenceName": elem => {
        var val = this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.ResidenceName');
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.SecondaryAdd') == "Y") {
          return val;
        }
      },
"PartA_GEN1.PersonalInfo.AlternateAddress.ResidenceNo": elem => {
        var val = this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.ResidenceNo');
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.SecondaryAdd') == "Y") {
          return val;
        }
      },
"PartA_GEN1.PersonalInfo.AlternateAddress.RoadOrStreet": elem => {
        var val = this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.RoadOrStreet');
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.SecondaryAdd') == "Y") {
          return val;
        }
      },
"PartA_GEN1.PersonalInfo.AlternateAddress.StateCode": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.AlternateAddress.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('PartA_GEN1.PersonalInfo.AlternateAddress.PinCode'));
        } else if (this.jsonService.getData('PartA_GEN1.PersonalInfo.AlternateAddress.ZipCode') != "") {
          return "99";
        }
      },
"PartA_GEN1.PersonalInfo.AlternateAddress.ZipCode": elem => {
        var val = this.jsonService.getData('PartA_GEN1.PersonalInfo.Address.ZipCode');
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.SecondaryAdd') == "Y") {
          return val;
        }
      },
"PartB_TI.AggregateIncome": elem => {
        var status = this.jsonService.getData('PartA_GEN1.PersonalInfo.Status');
        //var dob = this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB')
        var res = this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus');
        var ntr = this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime');
        var diff = this.jsonService.getData('PartB_TI.TotalIncome') - this.jsonService.getData('PartB_TI.IncChargeableTaxSplRates');
        var sum = 0.0;
        var xssr = 0;
        var xsr = 0;
        var xnr = 0;
        xssr = xssr * 1;
        xsr = xsr * 1;
        xnr = xnr * 1;
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1966-04-01") > 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1946-04-01") > 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        if (status == "I" && xnr == 1 && (res == "RES" || res == "NOR") && ntr == "Y" && diff <= 250000) {
          // fmt.Println("\n D1 sum :",sum)
        } else if (status == "I" && res == "NRI" && ntr == "Y" && diff <= 250000) {
          // fmt.Println("\n D2 sum :",sum)
        } else if (status == "I" && xsr == 1 && (res == "RES" || res == "NOR") && ntr == "Y" && diff <= 300000) {
          // fmt.Println("\n D3 sum :",sum)
        } else if (status == "I" && xssr == 1 && (res == "RES" || res == "NOR") && ntr == "Y" && diff <= 500000) {
          // fmt.Println("\n D4 sum :",sum)
        } else if (status == "H" && ntr == "Y" && diff <= 250000) {
          // fmt.Println("\n D5 sum :",sum)
        } else if (ntr == "N" && diff <= 400000) {
          // fmt.Println("\n D6 sum :",sum)
        } else {
          sum = diff + this.jsonService.getData('PartB_TI.NetAgricultureIncomeOrOtherIncomeForRate');
          // fmt.Println("\n D7 sum :",sum)
        }
        // fmt.Println("\n D8 sum :",sum)
        return sum;
      },
"PartB_TI.BalanceAfterSetoffLosses": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TI.TotalTI') - this.jsonService.getData('PartB_TI.CurrentYearLoss'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TI.BroughtFwdLossesSetoff": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleBFLA.TotalBFLossSetOff.TotBFLossSetoff'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TI.CapGain.CapGains30Per115BBH": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.IncmFromVDATrnsf');
        return sum;
      },
"PartB_TI.CapGain.LongTerm.LongTerm12_5Per": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYrCapGain'));
        return sum;
      },
"PartB_TI.CapGain.LongTerm.LongTermSplRateDTAA": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYrCapGain'));
        return sum;
      },
"PartB_TI.CapGain.LongTerm.TotalLongTerm": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('PartB_TI.CapGain.LongTerm.LongTerm12_5Per') + this.jsonService.getData('PartB_TI.CapGain.LongTerm.LongTermSplRateDTAA');
        return sum;
      },
"PartB_TI.CapGain.ShortTerm.ShortTerm20Per": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYrCapGain'));
        return sum;
      },
"PartB_TI.CapGain.ShortTerm.ShortTerm30Per": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYrCapGain'));
        return sum;
      },
"PartB_TI.CapGain.ShortTerm.ShortTermAppRate": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYrCapGain'));
        return sum;
      },
"PartB_TI.CapGain.ShortTerm.ShortTermSplRateDTAA": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYrCapGain'));
        return sum;
      },
"PartB_TI.CapGain.ShortTerm.TotalShortTerm": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('PartB_TI.CapGain.ShortTerm.ShortTerm20Per') + this.jsonService.getData('PartB_TI.CapGain.ShortTerm.ShortTerm30Per') + this.jsonService.getData('PartB_TI.CapGain.ShortTerm.ShortTermAppRate') + this.jsonService.getData('PartB_TI.CapGain.ShortTerm.ShortTermSplRateDTAA');
        return sum;
      },
"PartB_TI.CapGain.ShortTermLongTermTotal": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TI.CapGain.ShortTerm.TotalShortTerm') + this.jsonService.getData('PartB_TI.CapGain.LongTerm.TotalLongTerm'));
        return sum;
      },
"PartB_TI.CapGain.TotalCapGains": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('PartB_TI.CapGain.ShortTermLongTermTotal') + this.jsonService.getData('PartB_TI.CapGain.CapGains30Per115BBH');
        return sum;
      },
"PartB_TI.CurrentYearLoss": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalLossSetOff.TotHPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.TotalLossSetOff.TotOthSrcLossNoRaceHorseSetoff'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TI.DeductionsUnderScheduleVIA": elem => {
        var sum = 0.0;
        sum = Math.max(0, Math.min(this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.TotalChapVIADeductions'), this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112')));
        if (parseFloat(elem.value) != sum) {
          this.jsonService.globalVariables.set("recomputeOS3c", true);
        }
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TI.DeemedIncomeUs115JC": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC'));
        return sum;
      },
"PartB_TI.GrossTotalIncome": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TI.TotalTI') - this.jsonService.getData('PartB_TI.CurrentYearLoss') - this.jsonService.getData('PartB_TI.BroughtFwdLossesSetoff'));
        if (parseFloat(elem.value) != sum) {
          this.jsonService.globalVariables.set("recomputeOS3c", true);
        }
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TI.IncChargeTaxSplRate111A112": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleSI.TotSplRateInc'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TI.IncChargeableTaxSplRates": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleSI.ScheduleSI_TE1'));
        if (parseFloat(elem.value) != sum) {
          this.jsonService.globalVariables.set("recomputeOS3c", true);
        }
        return sum;
      },
"PartB_TI.IncFromOS.FromOwnRaceHorse": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleOS.IncFromOwnHorse.BalanceOwnRaceHorse'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TI.IncFromOS.IncChargblSplRate": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargeableSpecialRates'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TI.IncFromOS.OtherSrcThanOwnRaceHorse": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.BalanceNoRaceHorse'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TI.IncFromOS.TotIncFromOS": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TI.IncFromOS.OtherSrcThanOwnRaceHorse') + this.jsonService.getData('PartB_TI.IncFromOS.IncChargblSplRate') + this.jsonService.getData('PartB_TI.IncFromOS.FromOwnRaceHorse'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TI.IncomeFromHP": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleHP.TotalIncomeChargeableUnHP'));
        return sum;
      },
"PartB_TI.LossesOfCurrentYearCarriedFwd": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalLTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.OthSrcLossRaceHorseCF') + this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalHPPTILossCF') + this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalSTCGPTILossCF'));
        return sum;
      },
"PartB_TI.NetAgricultureIncomeOrOtherIncomeForRate": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleEI.NetAgriIncOrOthrIncRule7') > 5000) {
          sum = this.jsonService.getData('ScheduleEI.NetAgriIncOrOthrIncRule7');
        }
        return sum;
      },
"PartB_TI.Salaries": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleS.TotIncUnderHeadSalaries');
        return sum;
      },
"PartB_TI.TotalIncome": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.DeductionsUnderScheduleVIA'));
        var lastDigit = 0.0;
        lastDigit = sum % 10;
        if (sum > 0 && lastDigit != 0) {
          if (lastDigit < 5) {
            sum -= lastDigit;
          } else {
            sum += 10 - lastDigit;
          }
          return sum;
        } else {
          return sum;
        }
      },
"PartB_TI.TotalTI": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TI.Salaries') + this.jsonService.getData('PartB_TI.IncomeFromHP') + this.jsonService.getData('PartB_TI.CapGain.TotalCapGains') + this.jsonService.getData('PartB_TI.IncFromOS.TotIncFromOS'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TTI.AssetOutIndiaFlag": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "RES") {
          return "NO";
        }
      },
"PartB_TTI.ComputationOfTaxLiability.AggregateTaxInterestLiability": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.NetTaxLiability') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.TotalIntrstPay');
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.CreditUS115JD": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.GrossTaxLiability') > this.jsonService.getData('PartB_TTI.TotalTaxPayablDeemedTotInc')) {
          sum = this.jsonService.getData('ScheduleAMTC.TaxSection115JD');
        }
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.EducationCess": elem => {
        var sum = 0.0;
        sum = 0.04 * (this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnRebate') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TotalSurcharge'));
        sum = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.GrossTaxLiability": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnRebate');
        sum += this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TotalSurcharge');
        sum += this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.EducationCess');
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.GrossTaxPay.TaxDeferred17": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var Deftax17 = 0.0;
        var Deftax17_N = 0.0;
        var Deftax_N = 0.0;
        var Deftax_N_SC = 0.0;
        var Deftax_N_EC = 0.0;
        var Deftax_N_AgriRabate = 0.0;
        var agrgtInc = this.jsonService.getData('PartB_TI.AggregateIncome');
        var Esop_d = 0.0;
        var Deftax17_D = 0.0;
        var Deftax_D = 0.0;
        var Deftax_D_SC = 0.0;
        var Deftax_D_EC = 0.0;
        var Inc_Sal_Esop = 0.0;
        var outerArray = this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.Salarys.NatureOfPerquisites');
        var tempArr1 = [];
        if (this.jsonService.checkProperty(outerArray, "OthersIncDtls")) {
          tempArr1 = outerArray.OthersIncDtls;
        }
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            let tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(outerArray, "OthersIncDtls")) {
              var innerArray = tempElem1;
            }
            if (innerArray.NatureDesc == "16") {
              if (this.jsonService.checkProperty(innerArray, "OthAmount")) {
                Inc_Sal_Esop += innerArray.OthAmount;
              }
            }
          }
        }
        Esop_d = Math.min(Inc_Sal_Esop, Math.min(agrgtInc, this.jsonService.getData('ScheduleBFLA.Salary.IncBFLA.IncOfCurYrAfterSetOffBFLosses')));
        var SI_115BBE = 0.0;
        var tempArr2 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var arrSI = tempElem2;
            if (arrSI.SecCode == "5BBE" || arrSI.SecCode == "PTI_5BBE") {
              if (this.jsonService.checkProperty(arrSI, "SplRateIncTax")) {
                SI_115BBE += arrSI.SplRateIncTax;
              }
            }
          }
        }
        // fmt.Println("\n SI_115BBE  :",SI_115BBE)
        if (agrgtInc == 0) {
          Deftax_N = 0.0;
        } else {
          Deftax_N = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtNormalRatesOnAggrInc') * Esop_d / agrgtInc;
        }
        if (this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtNormalRatesOnAggrInc') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtSpecialRates') + SI_115BBE == 0) {
          Deftax_N_SC = 0.0;
        } else {
          Deftax_N_SC = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.SurchargeOnAboveCrore') * Deftax_N / (this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtNormalRatesOnAggrInc') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtSpecialRates') + SI_115BBE);
        }
        if (this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtNormalRatesOnAggrInc') == 0) {
          Deftax_N_AgriRabate = 0.0;
        } else {
          Deftax_N_AgriRabate = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.RebateOnAgriInc') * Deftax_N / this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtNormalRatesOnAggrInc');
        }
        Deftax_N_EC = (Deftax_N + Deftax_N_SC - Deftax_N_AgriRabate) * 0.04;
        Deftax17_N = Deftax_N + Deftax_N_SC - Deftax_N_AgriRabate + Deftax_N_EC;
        if (this.jsonService.getData('PartB_TI.DeemedIncomeUs115JC') == 0) {
          Deftax_D = 0.0;
        } else {
          Deftax_D = this.jsonService.getData('PartB_TTI.TaxPayDeemedTotIncUs115JC') * Esop_d / this.jsonService.getData('PartB_TI.DeemedIncomeUs115JC');
        }
        if (this.jsonService.getData('PartB_TTI.TaxPayDeemedTotIncUs115JC') == 0) {
          Deftax_D_SC = 0.0;
        } else {
          Deftax_D_SC = this.jsonService.getData('PartB_TTI.Surcharge') * Deftax_D / this.jsonService.getData('PartB_TTI.TaxPayDeemedTotIncUs115JC');
        }
        Deftax_D_EC = (Deftax_D + Deftax_D_SC) * 0.04;
        Deftax17_D = Deftax_D + Deftax_D_SC + Deftax_D_EC;
        if (this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.GrossTaxLiability') > this.jsonService.getData('PartB_TTI.TotalTaxPayablDeemedTotInc')) {
          Deftax17 = Deftax17_N;
        } else {
          Deftax17 = Deftax17_D;
        }
        return Deftax17;
      },
"PartB_TTI.ComputationOfTaxLiability.GrossTaxPay.TaxDeferredPayableCY": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleESOP.ScheduleESOP2122_Type.TaxPayableCurrentAY') + this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.TaxPayableCurrentAY') + this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.TaxPayableCurrentAY') + this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.TaxPayableCurrentAY') + this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.TaxPayableCurrentAY');
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.GrossTaxPay.TaxInc17": elem => {
        var sum = 0.0;
        sum = Math.max(0, Math.max(this.jsonService.getData('PartB_TTI.TotalTaxPayablDeemedTotInc'), this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.GrossTaxLiability')) - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.GrossTaxPay.TaxDeferred17'));
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.GrossTaxPayable": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('PartB_TTI.TotalTaxPayablDeemedTotInc'), this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.GrossTaxLiability'));
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.IntrstPay.FeeFurnish234I": elem => {
        var Returnfiledstatus = 0.0;
        var intrstPayUs234I = 0.0;
        Returnfiledstatus = this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec');
        var Dateoffilling = this.jsonService.globalVariables.get("systemDate");
        if (Returnfiledstatus == 17) {
          if (Dateoffilling > "2026-12-31" && Dateoffilling <= "2027-03-31") {
            if (this.jsonService.getData('PartB_TI.TotalIncome') > 500000) {
              intrstPayUs234I = 5000;
            } else {
              intrstPayUs234I = 1000;
            }
          }
        }
        var out = intrstPayUs234I;
        if (this.jsonService.globalVariables.get("234IUpdated")) {
          if (out != this.jsonService.globalVariables.get("234I")) {
            this.jsonService.globalVariables.set("234IUpdated", false);
            this.jsonService.globalVariables.set("234I", out);
            return out;
          } else {
            return;
          }
        }
        this.jsonService.globalVariables.set("234I", out);
        return out;
      },
"PartB_TTI.ComputationOfTaxLiability.IntrstPay.IntrstPayUs234A": elem => {
        //1.04.03
        var SAT1 = 0.0;
        var SAT2 = 0.0;
        var SAT3 = 0.0;
        var SAT4 = 0.0;
        var SAT5 = 0.0;
        var SAT6 = 0.0;
        var SAT7 = 0.0;
        var SAT8 = 0.0;
        var SAT9 = 0.0;
        var SAT10 = 0.0;
        var SAT11 = 0.0;
        var SAT12 = 0.0;
        var SAT13 = 0.0;
        var SAT14 = 0.0;
        var SAT15 = 0.0;
        var SAT16 = 0.0;
        var SAT17 = 0.0;
        var SAT18 = 0.0;
        var SAT19 = 0.0;
        var SAT20 = 0.0;
        var SAT21 = 0.0;
        var SAT22 = 0.0;
        var SAT23 = 0.0;
        var SAT24 = 0.0;
        var SAT25 = 0.0;
        var ShortFall = 0.0;
        var Int234B = 0.0;
        var Int234BOnPer = 0.0;
        var BalInt = 0.0;
        var SATPaid = 0.0;
        var BalIntAdj = 0.0;
        var SATAdj = 0.0;
        var Dateoffilling = this.jsonService.globalVariables.get("systemDate");
        var Returnfiledstatus = 0.0;
        Returnfiledstatus = this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec');
        var Revisedreturn = false;
        var UpdatedY = false;
        var status = this.jsonService.getData('PartA_GEN1.PersonalInfo.Status');
        if (Returnfiledstatus == 21) {
          UpdatedY = true;
        } else if (Returnfiledstatus == 17) {
          Revisedreturn = true;
        }
        var AdditionalTax = 0.0;
        var URefund = 0;
        var UTotRefund = 0;
        var SysCalculatedNetTaxLiability = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.NetTaxLiability');
        if (URefund != 0 && UTotRefund == 0) {
          AdditionalTax = URefund;
        }
        if (UTotRefund > 0) {
          AdditionalTax = AdditionalTax + UTotRefund;
        }
        if (Returnfiledstatus == 21) {
          SysCalculatedNetTaxLiability = SysCalculatedNetTaxLiability + AdditionalTax;
        }
        var Int234AOnPer = 0;
        var A234Final = 0.0;
        var DueDatefor234A = "2026-07-31";
        var DueDatefor234B = "2026-04-01";
        var Dateoffilling234A = this.jsonService.globalVariables.get("systemDate");
        var Dateoffillingrevised = this.jsonService.getData('PartA_GEN1.FilingStatus.OrigRetFiledDate');
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') == 17 || UpdatedY) {
          Dateoffilling234A = Dateoffillingrevised;
        }
        var MonthDiff = 0.0;
        var Delay234A = 0.0;
        if (Dateoffilling234A <= "2026-07-31") {
          Delay234A = 0;
        } else {
          MonthDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(Dateoffilling234A) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234A);
          var YearDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(Dateoffilling234A) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(DueDatefor234A);
          Delay234A = Math.max(0, MonthDiff + YearDiff * 12);
        }
        var monthDueDate234A = Number(itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234A));
        var minDelay234A = Math.min(Delay234A, 1);
        if (Delay234A > 0) {
          Delay234A = Delay234A + monthDueDate234A - 3.0;
          minDelay234A = minDelay234A + monthDueDate234A - 3.0;
        }
        var currMonth = 0;
        var Int234A = 0;
        var xssr = 0;
        var xsr = 0;
        var xnr = 0;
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
        var tempArr1 = this.jsonService.getData('ScheduleIT.TaxPayment');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-04-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-04-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT1 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-05-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-05-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT2 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-06-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-06-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT3 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-07-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-07-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT4 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-08-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-08-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT5 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-09-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-09-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT6 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-10-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-10-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT7 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-11-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-11-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT8 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-12-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-12-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT9 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-01-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-01-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT10 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-02-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-02-29") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT11 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-03-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-03-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT12 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-04-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-04-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT13 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-05-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-05-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT14 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-06-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-06-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT15 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-07-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-07-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT16 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-08-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-08-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT17 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-09-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-09-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT18 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-10-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-10-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT19 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-11-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-11-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT20 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-12-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-12-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT21 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-01-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-01-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT22 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-02-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-02-29") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT23 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-03-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-03-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT24 += arr.Amt;
              }
            }
          }
        }
        var CONST_NET_Limit = 10000;
        var CONST_ATP_Limit = 90;
        var NetReducedTax = SysCalculatedNetTaxLiability - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TDS') - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TCS');
        var is234BApplicable = false;
        if (NetReducedTax >= CONST_NET_Limit && this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.AdvanceTax') < CONST_ATP_Limit / 100 * NetReducedTax) {
          is234BApplicable = true;
        }
        ShortFall = Math.max(0, NetReducedTax - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.AdvanceTax'));
        var MonthDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(Dateoffilling) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234B) + 1;
        var YearDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(Dateoffilling) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(DueDatefor234B);
        var Delay = Math.max(0, MonthDiff + YearDiff * 12);
        var InterestDue = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.IntrstPayUs234C');
        var int234F = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.LateFilingFee234F');
        var int234I = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.FeeFurnish234I');
        var Jan = 10;
        var int234bflag = true;
        var res = "";
        res = this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus');
        if ((xsr == 1 || xssr == 1) && res == "RES" && status == "I") {
          int234bflag = false;
        }
        var i = 0.0;
        var shortamount = 0.0;
        for (i = 1; i <= Delay; i++) {
          currMonth = currMonth + 1;
          if (int234bflag) {
            if (this.jsonService.checkProperty(Math, "floor")) {
              Int234BOnPer = Math.floor(ShortFall * 0.01);
            }
            InterestDue = InterestDue + Int234BOnPer;
          }
          if (currMonth <= Delay234A && currMonth >= minDelay234A) {
            if (this.jsonService.checkProperty(Math, "floor")) {
              Int234AOnPer = Math.floor(ShortFall * 0.01);
            }
            Int234A = Int234A + Int234AOnPer;
            InterestDue = InterestDue + Int234AOnPer;
          }
          if (currMonth == minDelay234A) {
            InterestDue = InterestDue + int234F;
          }
          if (currMonth == Jan && Revisedreturn) {
            InterestDue = InterestDue + int234I;
          }
          if (i == 1) {
            SATPaid = SAT1;
          } else if (i == 2) {
            SATPaid = SAT2;
          } else if (i == 3) {
            SATPaid = SAT3;
          } else if (i == 4) {
            SATPaid = SAT4;
          } else if (i == 5) {
            SATPaid = SAT5;
          } else if (i == 6) {
            SATPaid = SAT6;
          } else if (i == 7) {
            SATPaid = SAT7;
          } else if (i == 8) {
            SATPaid = SAT8;
          } else if (i == 9) {
            SATPaid = SAT9;
          } else if (i == 10) {
            SATPaid = SAT10;
          } else if (i == 11) {
            SATPaid = SAT11;
          } else if (i == 12) {
            SATPaid = SAT12;
          } else if (i == 13) {
            SATPaid = SAT13;
          } else if (i == 14) {
            SATPaid = SAT14;
          } else if (i == 15) {
            SATPaid = SAT15;
          } else if (i == 16) {
            SATPaid = SAT16;
          } else if (i == 17) {
            SATPaid = SAT17;
          } else if (i == 18) {
            SATPaid = SAT18;
          } else if (i == 19) {
            SATPaid = SAT19;
          } else if (i == 20) {
            SATPaid = SAT20;
          } else if (i == 21) {
            SATPaid = SAT21;
          } else if (i == 22) {
            SATPaid = SAT22;
          } else if (i == 23) {
            SATPaid = SAT23;
          } else if (i == 24) {
            SATPaid = SAT24;
          }
          if (SATPaid < InterestDue) {
            InterestDue = InterestDue - SATPaid;
            SATPaid = 0;
          } else {
            SATPaid = SATPaid - InterestDue;
            InterestDue = 0;
          }
          ShortFall = Math.max(ShortFall - SATPaid, 0);
          Int234B = Int234B + Int234BOnPer;
        }
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(Dateoffilling, "2026-07-31") <= 0) {
          Int234B = 0;
        }
        //if (xnr == 0) {
        //    Int234B = 0 
        //}
        if ((xsr == 1 || xssr == 1) && res == "RES" && status == "I") {
          Int234B = 0;
        }
        if (!is234BApplicable) {
          Int234B = 0;
        }
        var out = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(Int234A, 0);
        if (this.jsonService.globalVariables.get("234AUpdated")) {
          if (out != this.jsonService.globalVariables.get("234A")) {
            this.jsonService.globalVariables.set("234AUpdated", false);
            this.jsonService.globalVariables.set("234A", out);
            return out;
          } else {
            return;
          }
        }
        this.jsonService.globalVariables.set("234A", out);
        return out;
      },
"PartB_TTI.ComputationOfTaxLiability.IntrstPay.IntrstPayUs234B": elem => {
        //1.04.03
        var SAT1 = 0.0;
        var SAT2 = 0.0;
        var SAT3 = 0.0;
        var SAT4 = 0.0;
        var SAT5 = 0.0;
        var SAT6 = 0.0;
        var SAT7 = 0.0;
        var SAT8 = 0.0;
        var SAT9 = 0.0;
        var SAT10 = 0.0;
        var SAT11 = 0.0;
        var SAT12 = 0.0;
        var SAT13 = 0.0;
        var SAT14 = 0.0;
        var SAT15 = 0.0;
        var SAT16 = 0.0;
        var SAT17 = 0.0;
        var SAT18 = 0.0;
        var SAT19 = 0.0;
        var SAT20 = 0.0;
        var SAT21 = 0.0;
        var SAT22 = 0.0;
        var SAT23 = 0.0;
        var SAT24 = 0.0;
        var SAT25 = 0.0;
        var ShortFall = 0.0;
        var Int234B = 0.0;
        var Int234BOnPer = 0.0;
        var BalInt = 0.0;
        var SATPaid = 0.0;
        var BalIntAdj = 0.0;
        var SATAdj = 0.0;
        var Dateoffilling = this.jsonService.globalVariables.get("systemDate");
        var Int234AOnPer = 0;
        var A234Final = 0.0;
        var Returnfiledstatus = 0.0;
        Returnfiledstatus = this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec');
        var UpdatedY = false;
        var Revisedreturn = false;
        if (Returnfiledstatus == 21) {
          UpdatedY = true;
        } else if (Returnfiledstatus == 17) {
          Revisedreturn = true;
        }
        var AdditionalTax = 0.0;
        var URefund = 0;
        var UTotRefund = 0;
        var SysCalculatedNetTaxLiability = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.NetTaxLiability');
        if (URefund != 0 && UTotRefund == 0) {
          AdditionalTax = URefund;
        }
        if (UTotRefund > 0) {
          AdditionalTax = AdditionalTax + UTotRefund;
        }
        if (Returnfiledstatus == 21) {
          SysCalculatedNetTaxLiability = SysCalculatedNetTaxLiability + AdditionalTax;
        }
        var DueDatefor234A = "2026-07-31";
        var DueDatefor234B = "2026-04-01";
        var Dateoffilling234A = this.jsonService.globalVariables.get("systemDate");
        var Dateoffillingrevised = this.jsonService.getData('PartA_GEN1.FilingStatus.OrigRetFiledDate');
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') == 17 || this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') == 19 || UpdatedY) {
          Dateoffilling234A = Dateoffillingrevised;
        }
        var Delay234A = 0.0;
        if (Dateoffilling234A <= "2026-07-31") {
          Delay234A = 0;
        } else {
          var MonthDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(Dateoffilling234A) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234A);
          var YearDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(Dateoffilling234A) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(DueDatefor234A);
          Delay234A = Math.max(0, MonthDiff + YearDiff * 12);
        }
        var monthDueDate234A = Number(itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234A));
        var minDelay234A = Math.min(Delay234A, 1);
        if (Delay234A > 0) {
          Delay234A = Delay234A + monthDueDate234A - 3.0;
          minDelay234A = minDelay234A + monthDueDate234A - 3.0;
        }
        var currMonth = 0;
        var Int234A = 0;
        var xssr = 0;
        var xsr = 0;
        var xnr = 0;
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
        var tempArr1 = this.jsonService.getData('ScheduleIT.TaxPayment');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-04-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-04-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT1 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-05-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-05-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT2 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-06-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-06-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT3 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-07-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-07-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT4 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-08-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-08-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT5 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-09-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-09-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT6 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-10-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-10-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT7 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-11-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-11-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT8 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-12-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2026-12-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT9 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-01-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-01-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT10 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-02-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-02-28") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT11 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-03-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-03-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT12 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-04-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-04-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT13 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-05-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-05-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT14 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-06-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-06-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT15 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-07-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-07-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT16 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-08-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-08-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT17 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-09-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-09-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT18 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-10-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-10-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT19 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-11-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-11-30") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT20 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-12-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2027-12-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT21 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-01-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-01-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT22 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-02-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-02-29") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT23 += arr.Amt;
              }
            }
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-03-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-03-31") <= 0) {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                SAT24 += arr.Amt;
              }
            }
          }
        }
        var CONST_NET_Limit = 10000;
        var CONST_ATP_Limit = 90;
        var NetReducedTax = SysCalculatedNetTaxLiability - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TDS') - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TCS');
        var is234BApplicable = false;
        if (NetReducedTax >= CONST_NET_Limit && this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.AdvanceTax') < CONST_ATP_Limit / 100 * NetReducedTax) {
          is234BApplicable = true;
        }
        ShortFall = Math.max(0, NetReducedTax - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.AdvanceTax'));
        var MonthDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(Dateoffilling) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234B) + 1;
        var YearDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(Dateoffilling) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(DueDatefor234B);
        var Delay = Math.max(0, MonthDiff + YearDiff * 12);
        var InterestDue = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.IntrstPayUs234C');
        var int234F = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.LateFilingFee234F');
        var int234I = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.FeeFurnish234I');
        var Jan = 10;
        var status = this.jsonService.getData('PartA_GEN1.PersonalInfo.Status');
        var res = "";
        res = this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus');
        var i = 0.0;
        var shortamount = 0.0;
        if ((xsr == 1 || xssr == 1) && res == "RES" && status == "I") {
          Int234B = 0;
        } else {
          for (i = 1; i <= Delay; i++) {
            currMonth = currMonth + 1;
            if (this.jsonService.checkProperty(Math, "floor")) {
              Int234BOnPer = Math.floor(ShortFall * 0.01);
            }
            InterestDue = InterestDue + Int234BOnPer;
            if (currMonth <= Delay234A && currMonth >= minDelay234A) {
              if (this.jsonService.checkProperty(Math, "floor")) {
                Int234AOnPer = Math.floor(ShortFall * 0.01);
              }
              Int234A = Int234A + Int234AOnPer;
              InterestDue = InterestDue + Int234AOnPer;
            }
            if (currMonth == minDelay234A) {
              InterestDue = InterestDue + int234F;
            }
            if (currMonth == Jan && Revisedreturn) {
              InterestDue = InterestDue + int234I;
            }
            if (i == 1) {
              SATPaid = SAT1;
            } else if (i == 2) {
              SATPaid = SAT2;
            } else if (i == 3) {
              SATPaid = SAT3;
            } else if (i == 4) {
              SATPaid = SAT4;
            } else if (i == 5) {
              SATPaid = SAT5;
            } else if (i == 6) {
              SATPaid = SAT6;
            } else if (i == 7) {
              SATPaid = SAT7;
            } else if (i == 8) {
              SATPaid = SAT8;
            } else if (i == 9) {
              SATPaid = SAT9;
            } else if (i == 10) {
              SATPaid = SAT10;
            } else if (i == 11) {
              SATPaid = SAT11;
            } else if (i == 12) {
              SATPaid = SAT12;
            } else if (i == 13) {
              SATPaid = SAT13;
            } else if (i == 14) {
              SATPaid = SAT14;
            } else if (i == 15) {
              SATPaid = SAT15;
            } else if (i == 16) {
              SATPaid = SAT16;
            } else if (i == 17) {
              SATPaid = SAT17;
            } else if (i == 18) {
              SATPaid = SAT18;
            } else if (i == 19) {
              SATPaid = SAT19;
            } else if (i == 20) {
              SATPaid = SAT20;
            } else if (i == 21) {
              SATPaid = SAT21;
            } else if (i == 22) {
              SATPaid = SAT22;
            } else if (i == 23) {
              SATPaid = SAT23;
            } else if (i == 24) {
              SATPaid = SAT24;
            }
            if (SATPaid < InterestDue) {
              InterestDue = InterestDue - SATPaid;
              SATPaid = 0;
            } else {
              SATPaid = SATPaid - InterestDue;
              InterestDue = 0;
            }
            ShortFall = Math.max(ShortFall - SATPaid, 0);
            Int234B = Int234B + Int234BOnPer;
          }
        }
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(Dateoffilling, "2026-03-31") <= 0) {
          Int234B = 0;
        }
        if (!is234BApplicable) {
          Int234B = 0;
        }
        var out = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(Int234B, 0);
        if (this.jsonService.globalVariables.get("234BUpdated")) {
          if (out != this.jsonService.globalVariables.get("234B")) {
            this.jsonService.globalVariables.set("234BUpdated", false);
            this.jsonService.globalVariables.set("234B", out);
            return out;
          } else {
            return;
          }
        }
        this.jsonService.globalVariables.set("234B", out);
        return out;
      },
"PartB_TTI.ComputationOfTaxLiability.IntrstPay.IntrstPayUs234C": elem => {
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
      },
"PartB_TTI.ComputationOfTaxLiability.IntrstPay.LateFilingFee234F": elem => {
        var Returnfiledstatus = 0.0;
        var GTI = 0.0;
        GTI = this.jsonService.getData('PartB_TI.GrossTotalIncome');
        var TI = 0.0;
        TI = this.jsonService.getData('PartB_TI.TotalIncome');
        if (GTI > 500000 && TI <= 500000) {
          GTI = TI;
        }
        var intrstPayUs234F = 0.0;
        intrstPayUs234F = 5000;
        Returnfiledstatus = this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec');
        // fmt.Println("\n D1 Returnfiledstatus  :",Returnfiledstatus)
        var Noofdays_verification = 0.0;
        Noofdays_verification = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.globalVariables.get("systemDate"), "2026-07-31");
        var Noofdays_verification1 = 0.0;
        Noofdays_verification1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.globalVariables.get("systemDate"), "2026-12-31");
        var UpdatedY = false;
        var Noofdays_OrigRetfileddate = 0.0;
        if (Returnfiledstatus == 17 || Returnfiledstatus == 18 || UpdatedY) {
          Noofdays_OrigRetfileddate = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.FilingStatus.OrigRetFiledDate'), "2026-07-31");
        } else if (Returnfiledstatus == 19) {
          Noofdays_OrigRetfileddate = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.FilingStatus.OrigRetFiledDate'), "2026-07-31");
          intrstPayUs234F = 0;
        }
        if (Returnfiledstatus == 14 || Returnfiledstatus == 15 || Returnfiledstatus == 16 || Returnfiledstatus == 20 || Noofdays_verification <= 0) {
          intrstPayUs234F = 0;
        } else if ((Returnfiledstatus == 13 || Returnfiledstatus == 11 || Returnfiledstatus == 12 || UpdatedY) && GTI <= 500000) {
          intrstPayUs234F = 1000;
        } else if ((Returnfiledstatus == 13 || Returnfiledstatus == 11 || Returnfiledstatus == 12 || UpdatedY) && GTI > 500000 && Noofdays_verification > 0 && Noofdays_verification1 <= 0) {
          intrstPayUs234F = 5000;
        } else if ((Returnfiledstatus == 17 || Returnfiledstatus == 18 || UpdatedY || this.jsonService.getData('PartB_TI.CurrentYearLoss') > 0) && Noofdays_OrigRetfileddate <= 0) {
          intrstPayUs234F = 0;
        } else if ((Returnfiledstatus == 17 || Returnfiledstatus == 18 || UpdatedY) && GTI <= 500000) {
          intrstPayUs234F = 1000;
        } else if ((Returnfiledstatus == 17 || Returnfiledstatus == 18 || UpdatedY) && GTI > 500000 && Noofdays_OrigRetfileddate > Noofdays_verification && Noofdays_OrigRetfileddate <= 0) {
          intrstPayUs234F = 5000;
        } else if (Returnfiledstatus == 19 && GTI <= 500000 && Noofdays_OrigRetfileddate > 0) {
          intrstPayUs234F = 1000;
        } else if (Returnfiledstatus == 19 && GTI > 500000 && Noofdays_OrigRetfileddate > 0) {
          intrstPayUs234F = 5000;
        }
        var xssr = 0;
        var xsr = 0;
        //var xnr = 0
        var xntr = 0;
        var Exem_TI = 0.0;
        var status = this.jsonService.getData('PartA_GEN1.PersonalInfo.Status');
        var res = this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus');
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          xntr = 1;
        }
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1966-04-02") >= 0) {
          //xnr = 1
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1946-04-02") >= 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        if (xntr == 1) {
          Exem_TI = 400000;
        } else {
          Exem_TI = 0.0;
          if (status == "I" && (res == "RES" || res == "NOR")) {
            Exem_TI = 250000;
            if (xsr == 1) {
              Exem_TI = 300000;
            }
            if (xssr == 1) {
              Exem_TI = 500000;
            }
          }
          if (status == "H" || res == "NRI") {
            Exem_TI = 250000;
          }
        }
        if (this.jsonService.getData('PartB_TI.GrossTotalIncome') <= Exem_TI && this.jsonService.getData('PartA_GEN1.FilingStatus.SeventhProvisio139') == "N") {
          intrstPayUs234F = 0;
        }
        // fmt.Println("\n D1 intrstPayUs234F  :",intrstPayUs234F)
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(intrstPayUs234F, 0);
      },
"PartB_TTI.ComputationOfTaxLiability.IntrstPay.TotalIntrstPay": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.IntrstPayUs234A') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.IntrstPayUs234B') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.IntrstPayUs234C') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.LateFilingFee234F') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.IntrstPay.FeeFurnish234I');
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.NetTaxLiability": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayAfterCreditUs115JD') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.TotTaxRelief'));
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.Rebate87A": elem => {
        var sum = 0.0;
        var totalTaxPayable = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxPayableOnTotInc');
        var taxspecialSum = 0.0;
        var taxnormalincome = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtNormalRatesOnAggrInc');
        var totincome = this.jsonService.getData('PartB_TI.TotalIncome');
        var specialrate = this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112');
        var tempArr1 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var specialtax112a = tempElem1;
            if (specialtax112a.SecCode == "2A_BE" || specialtax112a.SecCode == "2A" || specialtax112a.SecCode == "PTI_LTCG10P112A" || specialtax112a.SecCode == "PTI_LTCG12_5P112A") {
              if (this.jsonService.checkProperty(specialtax112a, "SplRateIncTax")) {
                taxspecialSum += specialtax112a.SplRateIncTax;
              }
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" && this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I") {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
            if (this.jsonService.getData('PartB_TI.TotalIncome') <= 500000) {
              if (taxspecialSum > 0) {
                sum = Math.min(12500, Math.max(0, totalTaxPayable - taxspecialSum));
              } else {
                sum = Math.min(12500, totalTaxPayable);
              }
            }
          } else {
            if (totincome - specialrate <= 1200000) {
              if (this.jsonService.checkProperty(Math, "min")) {
                sum = Math.min(60000, totalTaxPayable - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtSpecialRates'));
              }
            } else {
              var excessIncome = totincome - specialrate - 1200000;
              var payableTax = taxnormalincome - excessIncome;
              if (payableTax > 0) {
                sum = payableTax;
              }
            }
          }
        }
        if (this.jsonService.globalVariables.get("87AUpdated")) {
          if (sum != this.jsonService.globalVariables.get("87A")) {
            this.jsonService.globalVariables.set("87AUpdated", false);
            this.jsonService.globalVariables.set("87A", sum);
            return sum;
          } else {
            return;
          }
        }
        this.jsonService.globalVariables.set("87A", sum);
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.Surcharge25ofSI": elem => {
        var sum = 0.0;
        var sumBBE = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arrSI = tempElem1;
            if (arrSI.SecCode == "5BBE" || arrSI.SecCode == "PTI_5BBE") {
              if (this.jsonService.checkProperty(arrSI, "SplRateIncTax")) {
                sumBBE += arrSI.SplRateIncTax;
              }
            }
          }
        }
        sum = 0.25 * sumBBE;
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TTI.ComputationOfTaxLiability.Surcharge25ofSIBeforeMarginal": elem => {
        var sum = 0.0;
        var sumBBE = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arrSI = tempElem1;
            if (arrSI.SecCode == "5BBE" || arrSI.SecCode == "PTI_5BBE") {
              if (this.jsonService.checkProperty(arrSI, "SplRateIncTax")) {
                sumBBE += arrSI.SplRateIncTax;
              }
            }
          }
        }
        sum = 0.25 * sumBBE;
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TTI.ComputationOfTaxLiability.SurchargeOnAboveCrore": elem => {
        var maxi = 0.0;
        var maxib = 0.0;
        var TI_total = this.jsonService.getData('PartB_TI.TotalIncome');
        var aggregateInc = this.jsonService.getData('PartB_TI.AggregateIncome');
        var NetAgriInc = this.jsonService.getData('PartB_TI.NetAgricultureIncomeOrOtherIncomeForRate');
        var RebateOnAgri = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.RebateOnAgriInc');
        var TaxB = 0.0;
        var TaxBEnch = 0.0;
        var txi4 = 0.0;
        var txi5 = 0.0;
        var txi25 = 0.0;
        var txi10 = 0.0;
        var txi12_5 = 0.0;
        var txi15 = 0.0;
        var txi20 = 0.0;
        var txi30 = 0.0;
        var txi50 = 0.0;
        var txi60 = 0.0;
        var si4 = 0.0;
        var si5 = 0.0;
        var si10 = 0.0;
        var si12_5 = 0.0;
        var si12_5Ench = 0.0;
        var si15 = 0.0;
        var si15Ench = 0.0;
        var si20 = 0.0;
        var si25 = 0.0;
        var si30 = 0.0;
        var si50 = 0.0;
        var si60 = 0.0;
        var SCper_B = 0.0;
        var SC15_perB = 0.0;
        var TotSC_B = 0.0;
        var MR_A = 0.0;
        var MR_B = 0.0;
        var txi10Ench = 0.0;
        var txi12_5Ench = 0.0;
        var txi15Ench = 0.0;
        var txi20Ench = 0.0;
        var txi30Ench = 0.0;
        var txi10Ench_112a = 0.0;
        var si10Ench_112a = 0.0;
        var txi10Ench_115ad = 0.0;
        var si10Ench_115ad = 0.0;
        var txi12_5Ench_112a = 0.0;
        var si12_5Ench_112a = 0.0;
        var txi12_5Ench_115ad = 0.0;
        var si12_5Ench_115ad = 0.0;
        var taxbenefit1 = 0.0;
        var taxbenefit2 = 0.0;
        var taxbenefit3 = 0.0;
        var taxbenefit4 = 0.0;
        var Inc_OS_Div1aiii = 0.0;
        var Inc_OS_Div1ai = 0.0;
        var TI_totspcl = this.jsonService.getData('PartB_TI.IncChargeableTaxSplRates');
        var OSSW1 = 0.0;
        var NormalEHInc1 = 0.0;
        var osBFLA = 0.0;
        var TXN15per_ratio = 0.0;
        var TXN_15per1 = 0.0;
        var excessTaxBE = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arrysi = tempElem1;
            if (arrysi.SplRatePercent == 4) {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                si4 += arrysi.SplRateInc;
              }
            }
          }
        }
        //--------------------------------------
        var tempArr2 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var arrysi = tempElem2;
            if (arrysi.SplRatePercent == 5) {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                si5 += arrysi.SplRateInc;
              }
            }
          }
        }
        //--------------------------------------
        var tempArr3 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr3 != undefined) {
          for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
            var tempElem3 = tempArr3[itQ3];
            var arrysi = tempElem3;
            if (arrysi.SplRatePercent == 10) {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                si10 += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_pti10Per2A = 0.0;
        var Inc_SI_pti10Per = 0.0;
        var Inc_SI_2ABE = 0.0;
        var Inc_SI_5AC1c = 0.0;
        var tempArr4 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr4 != undefined) {
          for (let itQ4 = 0; itQ4 < tempArr4.length; itQ4++) {
            var tempElem4 = tempArr4[itQ4];
            var arrysi = tempElem4;
            if (arrysi.SecCode == "5AC1c") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5AC1c += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_5Eb = 0.0;
        var tempArr5 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr5 != undefined) {
          for (let itQ5 = 0; itQ5 < tempArr5.length; itQ5++) {
            var tempElem5 = tempArr5[itQ5];
            var arrysi = tempElem5;
            if (arrysi.SecCode == "5Eb") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5Eb += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_5ACA1b = 0.0;
        var tempArr6 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr6 != undefined) {
          for (let itQ6 = 0; itQ6 < tempArr6.length; itQ6++) {
            var tempElem6 = tempArr6[itQ6];
            var arrysi = tempElem6;
            if (arrysi.SecCode == "5ACA1b") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5ACA1b += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_5ADiii = 0.0;
        var tempArr7 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr7 != undefined) {
          for (let itQ7 = 0; itQ7 < tempArr7.length; itQ7++) {
            var tempElem7 = tempArr7[itQ7];
            var arrysi = tempElem7;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "5ADiii") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5ADiii += arrysi.SplRateInc;
              }
              //}
            }
          }
        }
        var Inc_SI_5ADiiipBE = 0.0;
        var Inc_SI_21ciiiBE = 0.0;
        var si10Ench = Inc_SI_21ciiiBE + Inc_SI_5ADiii;
        si10Ench_112a = Inc_SI_pti10Per2A + Inc_SI_2ABE;
        si10Ench_115ad = Inc_SI_5ADiiipBE;
        //--------------------------------------
        var tempArr8 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr8 != undefined) {
          for (let itQ8 = 0; itQ8 < tempArr8.length; itQ8++) {
            var tempElem8 = tempArr8[itQ8];
            var arrysi = tempElem8;
            if (arrysi.SplRatePercent == 12.5) {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                si12_5 += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_2A = 0.0;
        var tempArr9 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr9 != undefined) {
          for (let itQ9 = 0; itQ9 < tempArr9.length; itQ9++) {
            var tempElem9 = tempArr9[itQ9];
            var arrysi = tempElem9;
            if (arrysi.SecCode == "2A") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_2A += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_5ADiiip = 0.0;
        var tempArr10 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr10 != undefined) {
          for (let itQ10 = 0; itQ10 < tempArr10.length; itQ10++) {
            var tempElem10 = tempArr10[itQ10];
            var arrysi = tempElem10;
            if (arrysi.SecCode == "5ADiiiP") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5ADiiip += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_pti12_5Per2A = 0.0;
        var tempArr11 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr11 != undefined) {
          for (let itQ11 = 0; itQ11 < tempArr11.length; itQ11++) {
            var tempElem11 = tempArr11[itQ11];
            var arrysi = tempElem11;
            if (arrysi.SecCode == "PTI_LTCG12_5P112A") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_pti12_5Per2A += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_22 = 0.0;
        var tempArr12 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr12 != undefined) {
          for (let itQ12 = 0; itQ12 < tempArr12.length; itQ12++) {
            var tempElem12 = tempArr12[itQ12];
            var arrysi = tempElem12;
            if (arrysi.SecCode == "22") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_22 += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_21ciii = 0.0;
        var tempArr13 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr13 != undefined) {
          for (let itQ13 = 0; itQ13 < tempArr13.length; itQ13++) {
            var tempElem13 = tempArr13[itQ13];
            var arrysi = tempElem13;
            if (arrysi.SecCode == "21ciii") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_21ciii += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_21 = 0.0;
        var tempArr14 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr14 != undefined) {
          for (let itQ14 = 0; itQ14 < tempArr14.length; itQ14++) {
            var tempElem14 = tempArr14[itQ14];
            var arrysi = tempElem14;
            if (arrysi.SecCode == "21") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_21 += arrysi.SplRateInc;
              }
            }
          }
        }
        si12_5Ench = Inc_SI_22 + Inc_SI_21ciii + Inc_SI_21;
        si12_5Ench_112a = Inc_SI_2A + Inc_SI_pti12_5Per2A;
        si12_5Ench_115ad = Inc_SI_5ADiiip;
        si12_5 = si12_5 - si12_5Ench - si12_5Ench_112a - si12_5Ench_115ad;
        //--------------------------------------
        //--------------------------------------
        //--------------------------------------
        var tempArr15 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr15 != undefined) {
          for (let itQ15 = 0; itQ15 < tempArr15.length; itQ15++) {
            var tempElem15 = tempArr15[itQ15];
            var arrysi = tempElem15;
            if (arrysi.SplRatePercent == 20) {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                si20 += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_pti20P = 0.0;
        var tempArr16 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr16 != undefined) {
          for (let itQ16 = 0; itQ16 < tempArr16.length; itQ16++) {
            var tempElem16 = tempArr16[itQ16];
            var arrysi = tempElem16;
            if (arrysi.SecCode == "PTI_LTCG20P") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_pti20P += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_5Ea = 0.0;
        var tempArr17 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr17 != undefined) {
          for (let itQ17 = 0; itQ17 < tempArr17.length; itQ17++) {
            var tempElem17 = tempArr17[itQ17];
            var arrysi = tempElem17;
            if (arrysi.SecCode == "5Ea") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5Ea += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_5AD1iDiv = 0.0;
        var tempArr18 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr18 != undefined) {
          for (let itQ18 = 0; itQ18 < tempArr18.length; itQ18++) {
            var tempElem18 = tempArr18[itQ18];
            var arrysi = tempElem18;
            if (arrysi.SecCode == "5AD1iDiv") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5AD1iDiv += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_pti5AD1iDiv = 0.0;
        var tempArr19 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr19 != undefined) {
          for (let itQ19 = 0; itQ19 < tempArr19.length; itQ19++) {
            var tempElem19 = tempArr19[itQ19];
            var arrysi = tempElem19;
            if (arrysi.SecCode == "PTI_5AD1iDiv") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_pti5AD1iDiv += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_1A = 0.0;
        var tempArr20 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr20 != undefined) {
          for (let itQ20 = 0; itQ20 < tempArr20.length; itQ20++) {
            var tempElem20 = tempArr20[itQ20];
            var arrysi = tempElem20;
            if (arrysi.SecCode == "1A") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_1A += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_5AD1biip = 0.0;
        var tempArr21 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr21 != undefined) {
          for (let itQ21 = 0; itQ21 < tempArr21.length; itQ21++) {
            var tempElem21 = tempArr21[itQ21];
            var arrysi = tempElem21;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "5AD1biip") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5AD1biip += arrysi.SplRateInc;
              }
              //}
            }
          }
        }
        var Inc_SI_pti20Per = 0.0;
        var tempArr22 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr22 != undefined) {
          for (let itQ22 = 0; itQ22 < tempArr22.length; itQ22++) {
            var tempElem22 = tempArr22[itQ22];
            var arrysi = tempElem22;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "PTI_STCG20P") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_pti20Per += arrysi.SplRateInc;
              }
              //}
            }
          }
        }
        var Inc_SI_22BE = 0.0;
        var Inc_SI_21BE = 0.0;
        var si20Ench = Inc_SI_pti20P + Inc_SI_5AD1iDiv + Inc_SI_pti5AD1iDiv + Inc_SI_1A + Inc_SI_5AD1biip + Inc_SI_pti20Per + Inc_SI_22BE + Inc_SI_21BE;
        si20 = si20 - si20Ench;
        //--------------------------------------
        var tempArr23 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr23 != undefined) {
          for (let itQ23 = 0; itQ23 < tempArr23.length; itQ23++) {
            var tempElem23 = tempArr23[itQ23];
            var arrysi = tempElem23;
            if (arrysi.SplRatePercent == 25) {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                si25 += arrysi.SplRateInc;
              }
            }
          }
        }
        //--------------------------------------
        var tempArr24 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr24 != undefined) {
          for (let itQ24 = 0; itQ24 < tempArr24.length; itQ24++) {
            var tempElem24 = tempArr24[itQ24];
            var arrysi = tempElem24;
            if (arrysi.SplRatePercent == 30) {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                si30 += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_pti30Per = 0.0;
        var tempArr25 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr25 != undefined) {
          for (let itQ25 = 0; itQ25 < tempArr25.length; itQ25++) {
            var tempElem25 = tempArr25[itQ25];
            var arrysi = tempElem25;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "PTI_STCG30P") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_pti30Per += arrysi.SplRateInc;
              }
              //}
            }
          }
        }
        var Inc_SI_5ADii = 0.0;
        var tempArr26 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr26 != undefined) {
          for (let itQ26 = 0; itQ26 < tempArr26.length; itQ26++) {
            var tempElem26 = tempArr26[itQ26];
            var arrysi = tempElem26;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "5ADii") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5ADii += arrysi.SplRateInc;
              }
              //}
            }
          }
        }
        var si30Ench = Inc_SI_pti30Per + Inc_SI_5ADii;
        si30 = si30 - si30Ench;
        //--------------------------------------
        var tempArr27 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr27 != undefined) {
          for (let itQ27 = 0; itQ27 < tempArr27.length; itQ27++) {
            var tempElem27 = tempArr27[itQ27];
            var arrysi = tempElem27;
            if (arrysi.SplRatePercent == 50) {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                si50 += arrysi.SplRateInc;
              }
            }
          }
        }
        //--------------------------------------
        var tempArr28 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr28 != undefined) {
          for (let itQ28 = 0; itQ28 < tempArr28.length; itQ28++) {
            var tempElem28 = tempArr28[itQ28];
            var arrysi = tempElem28;
            if (arrysi.SplRatePercent == 60) {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                si60 += arrysi.SplRateInc;
              }
            }
          }
        }
        //--------------------------------------
        if (TI_total > 50000000) {
          maxi = 50000000;
          //SCper_B = 25
          //SC15_perB = 15 
        }
        if (TI_total > 20000000 && TI_total <= 50000000) {
          maxi = 20000000;
          //SCper_B = 15
          //SC15_perB = 15
        }
        if (TI_total > 10000000 && TI_total <= 20000000) {
          maxi = 10000000;
          //SCper_B = 10
          //SC15_perB = 10
        }
        if (TI_total > 5000000 && TI_total <= 10000000) {
          maxi = 5000000;
        }
        maxib = maxi;
        var maxi1 = maxi;
        var txi5Normal = 0.0;
        if (NetAgriInc > 5000) {
          maxi = maxi + NetAgriInc;
        }
        var xssr = 0;
        var xsr = 0;
        var xnr = 0;
        var ntr = 0;
        var txi20Ench_SI = 0.0;
        var SI_maxi = 0.0; //included cut off income
        var txi20_SI = 0.0;
        var txi10_SI = 0.0;
        var txi15_SI = 0.0;
        var txi30_SI = 0.0;
        var si5_SI = 0.0;
        xssr = xssr * 1;
        xsr = xsr * 1;
        xnr = xnr * 1;
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1966-04-01") > 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1946-04-01") > 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          ntr = 1;
        }
        var cutoffAggInc = aggregateInc - Math.max(0, TI_total - maxib);
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          if (xnr == 1) {
            txi4 = si4;
            maxi = maxi - txi4;
            if (maxi < 0) {
              txi4 = txi4 + maxi;
              maxi = 0.0;
            }
            if (txi4 < 0) {
              maxi = 0.0;
              txi4 = Math.max(0, txi4);
            }
            SI_maxi += txi4;
            txi5 = Math.min(250000, Math.max(0, aggregateInc - 250000));
            txi5Normal = txi5;
            txi5 += si5;
            if (txi5Normal == 0) {
              maxi1 = maxi + txi4;
            } else {
              maxi = maxi - 250000;
            }
            maxi = maxi - txi5;
            if (maxi < 0) {
              txi5 = txi5 + maxi;
              maxi = 0.0;
            }
            if (txi5 < 0) {
              maxi = 0.0;
              txi5 = Math.max(0, txi5);
            }
            if (txi5 >= si5) {
              si5_SI = si5;
              SI_maxi += si5_SI;
            }
            txi10Ench_112a = si10Ench_112a;
            maxi = maxi - txi10Ench_112a;
            if (maxi < 0) {
              txi10Ench_112a = txi10Ench_112a + maxi;
              maxi = 0.0;
            }
            if (txi10Ench_112a < 0) {
              maxi = 0.0;
              txi10Ench_112a = Math.max(0, txi10Ench_112a);
            }
            SI_maxi += txi10Ench_112a;
            txi10Ench_115ad = si10Ench_115ad;
            maxi = maxi - txi10Ench_115ad;
            if (maxi < 0) {
              txi10Ench_115ad = txi10Ench_115ad + maxi;
              maxi = 0.0;
            }
            if (txi10Ench_115ad < 0) {
              maxi = 0.0;
              txi10Ench_115ad = Math.max(0, txi10Ench_115ad);
            }
            SI_maxi += txi10Ench_115ad;
            txi10 += si10;
            txi10Ench = si10Ench;
            maxi = maxi - txi10 - txi10Ench;
            if (maxi < 0) {
              txi10 = txi10 + maxi;
              maxi = 0.0;
            }
            if (txi10 < 0) {
              txi10Ench = txi10Ench + txi10;
              maxi = 0.0;
              txi10 = Math.max(0, txi10);
              txi10Ench = Math.max(0, txi10Ench);
            }
            SI_maxi += txi10Ench + txi10;
            txi12_5Ench_112a = si12_5Ench_112a;
            maxi = maxi - txi12_5Ench_112a;
            if (maxi < 0) {
              txi12_5Ench_112a = txi12_5Ench_112a + maxi;
              maxi = 0.0;
            }
            if (txi12_5Ench_112a < 0) {
              maxi = 0.0;
              txi12_5Ench_112a = Math.max(0, txi12_5Ench_112a);
            }
            SI_maxi += txi12_5Ench_112a;
            txi12_5Ench_115ad = si12_5Ench_115ad;
            maxi = maxi - txi12_5Ench_115ad;
            if (maxi < 0) {
              txi12_5Ench_115ad = txi12_5Ench_115ad + maxi;
              maxi = 0.0;
            }
            if (txi12_5Ench_115ad < 0) {
              maxi = 0.0;
              txi12_5Ench_115ad = Math.max(0, txi12_5Ench_115ad);
            }
            SI_maxi += txi12_5Ench_115ad;
            txi12_5 += si12_5;
            txi12_5Ench = si12_5Ench;
            maxi = maxi - txi12_5 - txi12_5Ench;
            if (maxi < 0) {
              txi12_5 = txi12_5 + maxi;
              maxi = 0.0;
            }
            if (txi12_5 < 0) {
              txi12_5Ench = txi12_5Ench + txi12_5;
              maxi = 0.0;
              txi12_5 = Math.max(0, txi12_5);
              txi12_5Ench = Math.max(0, txi12_5Ench);
            }
            SI_maxi += txi12_5Ench + txi12_5;
            txi15 += si15;
            txi15Ench = si15Ench;
            maxi = maxi - txi15 - txi15Ench;
            if (maxi < 0) {
              txi15 = txi15 + maxi;
              maxi = 0.0;
            }
            if (txi15 < 0) {
              txi15Ench = txi15Ench + txi15;
              maxi = 0.0;
              txi15 = Math.max(0, txi15);
              txi15Ench = Math.max(0, txi15Ench);
            }
            SI_maxi += txi15Ench;
            // txi20 = Math.min(500000,Math.max(0,aggregateInc-500000))
            // txi20 += si20 
            // txi20Ench = si20Ench
            // maxi = maxi - txi20 - txi20Ench
            // if (maxi < 0){
            // txi20 = txi20 + maxi
            // maxi = 0.0
            // }
            // if (txi20 < 0){
            // txi20Ench = txi20Ench + txi20
            // maxi = 0.0
            // txi20 = Math.max(0,txi20)
            // txi20Ench = Math.max(0,txi20Ench)
            // }
            txi20Ench = si20Ench;
            maxi = maxi - txi20Ench;
            if (maxi < 0) {
              txi20Ench = txi20Ench + maxi;
              maxi = 0.0;
            }
            if (txi20Ench < 0) {
              maxi = 0.0;
              txi20Ench = Math.max(0, txi20Ench);
            }
            txi20Ench_SI = txi20Ench;
            SI_maxi += txi20Ench_SI;
            txi20 = Math.min(500000, Math.max(0, aggregateInc - 500000));
            txi20 += si20;
            maxi = maxi - txi20;
            if (maxi < 0) {
              txi20 = txi20 + maxi;
              maxi = 0.0;
            }
            if (txi20 < 0) {
              maxi = 0.0;
              txi20 = Math.max(0, txi20);
            }
            if (txi20 > si20) {
              txi20_SI = Math.min(si20, txi20 - Math.min(500000, Math.max(0, aggregateInc - 500000)));
            }
            SI_maxi += txi20_SI;
            // txi30 = Math.max(0,aggregateInc-1000000)
            // txi30 += si30 
            // txi30Ench = si30Ench
            // maxi = maxi - txi30 - txi30Ench
            // if (maxi < 0){
            // txi30 = txi30 + maxi
            // maxi = 0.0
            // }
            // if (txi30 < 0){
            // txi30Ench = txi30Ench + txi30
            // maxi = 0.0
            // txi30 = Math.max(0,txi30)
            // txi30Ench = Math.max(0,txi30Ench)
            // }
            txi30Ench = si30Ench;
            maxi = maxi - txi30Ench;
            if (maxi < 0) {
              txi30Ench = txi30Ench + maxi;
              maxi = 0.0;
            }
            if (txi30Ench < 0) {
              maxi = 0.0;
              txi30Ench = Math.max(0, txi30Ench);
            }
            SI_maxi += txi30Ench;
            txi30 = Math.max(0, cutoffAggInc - 1000000);
            txi30 += si30;
            maxi = maxi - txi30;
            if (maxi < 0) {
              txi30 = txi30 + maxi;
              maxi = 0.0;
            }
            if (txi30 < 0) {
              maxi = 0.0;
              txi30 = Math.max(0, txi30);
            }
            if (txi30 > si30) {
              SI_maxi += Math.min(si30, txi30 - Math.max(0, cutoffAggInc - 1000000));
            }
            txi50 = si50;
            maxi = maxi - txi50;
            if (maxi < 0) {
              txi50 = txi50 + maxi;
              maxi = 0.0;
            }
            if (txi50 < 0) {
              maxi = 0.0;
              txi50 = Math.max(0, txi50);
            }
            SI_maxi += txi50;
            txi60 = si60;
            maxi = maxi - txi60;
            if (maxi < 0) {
              txi60 = txi60 + maxi;
              maxi = 0.0;
            }
            if (txi60 < 0) {
              maxi = 0.0;
              txi60 = Math.max(0, txi60);
            }
            SI_maxi += txi60;
          }
          if (xsr == 1) {
            txi4 = si4;
            maxi = maxi - txi4;
            if (maxi < 0) {
              txi4 = txi4 + maxi;
              maxi = 0.0;
            }
            if (txi4 < 0) {
              maxi = 0.0;
              txi4 = Math.max(0, txi4);
            }
            SI_maxi += txi4;
            txi5 = Math.min(200000, Math.max(0, aggregateInc - 300000));
            txi5Normal = txi5;
            txi5 += si5;
            if (txi5Normal == 0) {
              maxi1 = maxi + txi4;
            } else {
              maxi = maxi - 300000;
            }
            maxi = maxi - txi5;
            if (maxi < 0) {
              txi5 = txi5 + maxi;
              maxi = 0.0;
            }
            if (txi5 < 0) {
              maxi = 0.0;
              txi5 = Math.max(0, txi5);
            }
            if (txi5 >= si5) {
              si5_SI = si5;
              SI_maxi += si5_SI;
            }
            txi10Ench_112a = si10Ench_112a;
            maxi = maxi - txi10Ench_112a;
            if (maxi < 0) {
              txi10Ench_112a = txi10Ench_112a + maxi;
              maxi = 0.0;
            }
            if (txi10Ench_112a < 0) {
              maxi = 0.0;
              txi10Ench_112a = Math.max(0, txi10Ench_112a);
            }
            SI_maxi += txi10Ench_112a;
            txi10Ench_115ad = si10Ench_115ad;
            maxi = maxi - txi10Ench_115ad;
            if (maxi < 0) {
              txi10Ench_115ad = txi10Ench_115ad + maxi;
              maxi = 0.0;
            }
            if (txi10Ench_115ad < 0) {
              maxi = 0.0;
              txi10Ench_115ad = Math.max(0, txi10Ench_115ad);
            }
            SI_maxi += txi10Ench_115ad;
            txi10 += si10;
            txi10Ench = si10Ench;
            maxi = maxi - txi10 - txi10Ench;
            if (maxi < 0) {
              txi10 = txi10 + maxi;
              maxi = 0.0;
            }
            if (txi10 < 0) {
              txi10Ench = txi10Ench + txi10;
              maxi = 0.0;
              txi10 = Math.max(0, txi10);
              txi10Ench = Math.max(0, txi10Ench);
            }
            SI_maxi += txi10Ench + txi10;
            txi12_5Ench_112a = si12_5Ench_112a;
            maxi = maxi - txi12_5Ench_112a;
            if (maxi < 0) {
              txi12_5Ench_112a = txi12_5Ench_112a + maxi;
              maxi = 0.0;
            }
            if (txi12_5Ench_112a < 0) {
              maxi = 0.0;
              txi12_5Ench_112a = Math.max(0, txi12_5Ench_112a);
            }
            SI_maxi += txi12_5Ench_112a;
            txi12_5Ench_115ad = si12_5Ench_115ad;
            maxi = maxi - txi12_5Ench_115ad;
            if (maxi < 0) {
              txi12_5Ench_115ad = txi12_5Ench_115ad + maxi;
              maxi = 0.0;
            }
            if (txi12_5Ench_115ad < 0) {
              maxi = 0.0;
              txi12_5Ench_115ad = Math.max(0, txi12_5Ench_115ad);
            }
            SI_maxi += txi12_5Ench_115ad;
            txi12_5 += si12_5;
            txi12_5Ench = si12_5Ench;
            maxi = maxi - txi12_5 - txi12_5Ench;
            if (maxi < 0) {
              txi12_5 = txi12_5 + maxi;
              maxi = 0.0;
            }
            if (txi12_5 < 0) {
              txi12_5Ench = txi12_5Ench + txi12_5;
              maxi = 0.0;
              txi12_5 = Math.max(0, txi12_5);
              txi12_5Ench = Math.max(0, txi12_5Ench);
            }
            SI_maxi += txi12_5Ench + txi12_5;
            txi15 += si15;
            txi15Ench = si15Ench;
            maxi = maxi - txi15 - txi15Ench;
            if (maxi < 0) {
              txi15 = txi15 + maxi;
              maxi = 0.0;
            }
            if (txi15 < 0) {
              txi15Ench = txi15Ench + txi15;
              maxi = 0.0;
              txi15 = Math.max(0, txi15);
              txi15Ench = Math.max(0, txi15Ench);
            }
            SI_maxi += txi15Ench;
            // txi20 = Math.min(500000,Math.max(0,aggregateInc-500000))
            // txi20 += si20 
            // txi20Ench = si20Ench
            // maxi = maxi - txi20 - txi20Ench
            // if (maxi < 0){
            // txi20 = txi20 + maxi
            // maxi = 0.0
            // }
            // if (txi20 < 0){
            // txi20Ench = txi20Ench + txi20
            // maxi = 0.0
            // txi20 = Math.max(0,txi20)
            // txi20Ench = Math.max(0,txi20Ench)
            // }
            txi20Ench = si20Ench;
            maxi = maxi - txi20Ench;
            if (maxi < 0) {
              txi20Ench = txi20Ench + maxi;
              maxi = 0.0;
            }
            if (txi20Ench < 0) {
              maxi = 0.0;
              txi20Ench = Math.max(0, txi20Ench);
            }
            txi20Ench_SI = txi20Ench;
            SI_maxi += txi20Ench_SI;
            txi20 = Math.min(500000, Math.max(0, aggregateInc - 500000));
            txi20 += si20;
            maxi = maxi - txi20;
            if (maxi < 0) {
              txi20 = txi20 + maxi;
              maxi = 0.0;
            }
            if (txi20 < 0) {
              maxi = 0.0;
              txi20 = Math.max(0, txi20);
            }
            if (txi20 > si20) {
              txi20_SI = Math.min(si20, txi20 - Math.min(500000, Math.max(0, aggregateInc - 500000)));
            }
            SI_maxi += txi20_SI;
            // txi30 = Math.max(0,aggregateInc-1000000)
            // txi30 += si30 
            // txi30Ench = si30Ench
            // maxi = maxi - txi30 - txi30Ench
            // if (maxi < 0){
            // txi30 = txi30 + maxi
            // maxi = 0.0
            // }
            // if (txi30 < 0){
            // txi30Ench = txi30Ench + txi30
            // maxi = 0.0
            // txi30 = Math.max(0,txi30)
            // txi30Ench = Math.max(0,txi30Ench)
            // }
            txi30Ench = si30Ench;
            maxi = maxi - txi30Ench;
            if (maxi < 0) {
              txi30Ench = txi30Ench + maxi;
              maxi = 0.0;
            }
            if (txi30Ench < 0) {
              maxi = 0.0;
              txi30Ench = Math.max(0, txi30Ench);
            }
            SI_maxi += txi30Ench;
            txi30 = Math.max(0, cutoffAggInc - 1000000);
            txi30 += si30;
            maxi = maxi - txi30;
            if (maxi < 0) {
              txi30 = txi30 + maxi;
              maxi = 0.0;
            }
            if (txi30 < 0) {
              maxi = 0.0;
              txi30 = Math.max(0, txi30);
            }
            if (txi30 > si30) {
              SI_maxi += Math.min(si30, txi30 - Math.max(0, cutoffAggInc - 1000000));
            }
            txi50 = si50;
            maxi = maxi - txi50;
            if (maxi < 0) {
              txi50 = txi50 + maxi;
              maxi = 0.0;
            }
            if (txi50 < 0) {
              maxi = 0.0;
              txi50 = Math.max(0, txi50);
            }
            SI_maxi += txi50;
            txi60 = si60;
            maxi = maxi - txi60;
            if (maxi < 0) {
              txi60 = txi60 + maxi;
              maxi = 0.0;
            }
            if (txi60 < 0) {
              maxi = 0.0;
              txi60 = Math.max(0, txi60);
            }
            SI_maxi += txi60;
          }
          if (xssr == 1) {
            txi4 = si4;
            maxi = maxi - txi4;
            if (maxi < 0) {
              txi4 = txi4 + maxi;
              maxi = 0.0;
            }
            if (txi4 < 0) {
              maxi = 0.0;
              txi4 = Math.max(0, txi4);
            }
            SI_maxi += txi4;
            txi5 = Math.min(500000, Math.max(0, aggregateInc - 500000));
            txi5Normal = txi5;
            txi5 += si5;
            if (txi5Normal == 0) {
              maxi1 = maxi + txi4;
            }
            maxi = maxi - txi5;
            if (maxi < 0) {
              txi5 = txi5 + maxi;
              maxi = 0.0;
            }
            if (txi5 < 0) {
              maxi = 0.0;
              txi5 = Math.max(0, txi5);
            }
            if (txi5 >= si5) {
              si5_SI = si5;
              SI_maxi += si5_SI;
            }
            txi10Ench_112a = si10Ench_112a;
            maxi = maxi - txi10Ench_112a;
            if (maxi < 0) {
              txi10Ench_112a = txi10Ench_112a + maxi;
              maxi = 0.0;
            }
            if (txi10Ench_112a < 0) {
              maxi = 0.0;
              txi10Ench_112a = Math.max(0, txi10Ench_112a);
            }
            SI_maxi += txi10Ench_112a;
            txi10Ench_115ad = si10Ench_115ad;
            maxi = maxi - txi10Ench_115ad;
            if (maxi < 0) {
              txi10Ench_115ad = txi10Ench_115ad + maxi;
              maxi = 0.0;
            }
            if (txi10Ench_115ad < 0) {
              maxi = 0.0;
              txi10Ench_115ad = Math.max(0, txi10Ench_115ad);
            }
            SI_maxi += txi10Ench_115ad;
            txi10 += si10;
            txi10Ench = si10Ench;
            maxi = maxi - txi10 - txi10Ench;
            if (maxi < 0) {
              txi10 = txi10 + maxi;
              maxi = 0.0;
            }
            if (txi10 < 0) {
              txi10Ench = txi10Ench + txi10;
              maxi = 0.0;
              txi10 = Math.max(0, txi10);
              txi10Ench = Math.max(0, txi10Ench);
            }
            SI_maxi += txi10Ench + txi10;
            txi12_5Ench_112a = si12_5Ench_112a;
            maxi = maxi - txi12_5Ench_112a;
            if (maxi < 0) {
              txi12_5Ench_112a = txi12_5Ench_112a + maxi;
              maxi = 0.0;
            }
            if (txi12_5Ench_112a < 0) {
              maxi = 0.0;
              txi12_5Ench_112a = Math.max(0, txi12_5Ench_112a);
            }
            SI_maxi += txi12_5Ench_112a;
            txi12_5Ench_115ad = si12_5Ench_115ad;
            maxi = maxi - txi12_5Ench_115ad;
            if (maxi < 0) {
              txi12_5Ench_115ad = txi12_5Ench_115ad + maxi;
              maxi = 0.0;
            }
            if (txi12_5Ench_115ad < 0) {
              maxi = 0.0;
              txi12_5Ench_115ad = Math.max(0, txi12_5Ench_115ad);
            }
            SI_maxi += txi12_5Ench_115ad;
            txi12_5 += si12_5;
            txi12_5Ench = si12_5Ench;
            maxi = maxi - txi12_5 - txi12_5Ench;
            if (maxi < 0) {
              txi12_5 = txi12_5 + maxi;
              maxi = 0.0;
            }
            if (txi12_5 < 0) {
              txi12_5Ench = txi12_5Ench + txi12_5;
              maxi = 0.0;
              txi12_5 = Math.max(0, txi12_5);
              txi12_5Ench = Math.max(0, txi12_5Ench);
            }
            SI_maxi += txi12_5Ench + txi12_5;
            txi15 += si15;
            txi15Ench = si15Ench;
            maxi = maxi - txi15 - txi15Ench;
            if (maxi < 0) {
              txi15 = txi15 + maxi;
              maxi = 0.0;
            }
            if (txi15 < 0) {
              txi15Ench = txi15Ench + txi15;
              maxi = 0.0;
              txi15 = Math.max(0, txi15);
              txi15Ench = Math.max(0, txi15Ench);
            }
            SI_maxi += txi15Ench;
            // txi20 = Math.min(500000,Math.max(0,aggregateInc-500000))
            // txi20 += si20 
            // txi20Ench = si20Ench
            // maxi = maxi - txi20 - txi20Ench
            // if (maxi < 0){
            // txi20 = txi20 + maxi
            // maxi = 0.0
            // }
            // if (txi20 < 0){
            // txi20Ench = txi20Ench + txi20
            // maxi = 0.0
            // txi20 = Math.max(0,txi20)
            // txi20Ench = Math.max(0,txi20Ench)
            // }
            txi20Ench = si20Ench;
            maxi = maxi - txi20Ench;
            if (maxi < 0) {
              txi20Ench = txi20Ench + maxi;
              maxi = 0.0;
            }
            if (txi20Ench < 0) {
              maxi = 0.0;
              txi20Ench = Math.max(0, txi20Ench);
            }
            txi20Ench_SI = txi20Ench;
            SI_maxi += txi20Ench_SI;
            txi20 = Math.min(500000, Math.max(0, aggregateInc - 500000));
            txi20 += si20;
            maxi = maxi - txi20;
            if (maxi < 0) {
              txi20 = txi20 + maxi;
              maxi = 0.0;
            }
            if (txi20 < 0) {
              maxi = 0.0;
              txi20 = Math.max(0, txi20);
            }
            if (txi20 > si20) {
              txi20_SI = Math.min(si20, txi20 - Math.min(500000, Math.max(0, aggregateInc - 500000)));
            }
            SI_maxi += txi20_SI;
            // txi30 = Math.max(0,aggregateInc-1000000)
            // txi30 += si30 
            // txi30Ench = si30Ench
            // maxi = maxi - txi30 - txi30Ench
            // if (maxi < 0){
            // txi30 = txi30 + maxi
            // maxi = 0.0
            // }
            // if (txi30 < 0){
            // txi30Ench = txi30Ench + txi30
            // maxi = 0.0
            // txi30 = Math.max(0,txi30)
            // txi30Ench = Math.max(0,txi30Ench)
            // }
            txi30Ench = si30Ench;
            maxi = maxi - txi30Ench;
            if (maxi < 0) {
              txi30Ench = txi30Ench + maxi;
              maxi = 0.0;
            }
            if (txi30Ench < 0) {
              maxi = 0.0;
              txi30Ench = Math.max(0, txi30Ench);
            }
            SI_maxi += txi30Ench;
            txi30 = Math.max(0, cutoffAggInc - 1000000);
            txi30 += si30;
            maxi = maxi - txi30;
            if (maxi < 0) {
              txi30 = txi30 + maxi;
              maxi = 0.0;
            }
            if (txi30 < 0) {
              maxi = 0.0;
              txi30 = Math.max(0, txi30);
            }
            if (txi30 > si30) {
              SI_maxi += Math.min(si30, txi30 - Math.max(0, cutoffAggInc - 1000000));
            }
            txi50 = si50;
            maxi = maxi - txi50;
            if (maxi < 0) {
              txi50 = txi50 + maxi;
              maxi = 0.0;
            }
            if (txi50 < 0) {
              maxi = 0.0;
              txi50 = Math.max(0, txi50);
            }
            SI_maxi += txi50;
            txi60 = si60;
            maxi = maxi - txi60;
            if (maxi < 0) {
              txi60 = txi60 + maxi;
              maxi = 0.0;
            }
            if (txi60 < 0) {
              maxi = 0.0;
              txi60 = Math.max(0, txi60);
            }
            SI_maxi += txi60;
          }
        }
        if (ntr == 1) {
          txi4 = si4;
          maxi = maxi - txi4;
          if (maxi < 0) {
            txi4 = txi4 + maxi;
            maxi = 0.0;
          }
          if (txi4 < 0) {
            maxi = 0.0;
            txi4 = Math.max(0, txi4);
          }
          SI_maxi += txi4;
          txi5 = Math.min(400000, Math.max(0, aggregateInc - 400000));
          txi5Normal = txi5;
          txi5 += si5;
          if (txi5Normal == 0) {
            maxi1 = maxi + txi4;
          } else {
            maxi = maxi - 400000;
          }
          maxi = maxi - txi5;
          if (maxi < 0) {
            txi5 = txi5 + maxi;
            maxi = 0.0;
          }
          if (txi5 < 0) {
            maxi = 0.0;
            txi5 = Math.max(0, txi5);
          }
          if (txi5 >= si5) {
            si5_SI = si5;
            SI_maxi += si5_SI;
          }
          txi10Ench_112a = si10Ench_112a;
          maxi = maxi - txi10Ench_112a;
          if (maxi < 0) {
            txi10Ench_112a = txi10Ench_112a + maxi;
            maxi = 0.0;
          }
          if (txi10Ench_112a < 0) {
            maxi = 0.0;
            txi10Ench_112a = Math.max(0, txi10Ench_112a);
          }
          SI_maxi += txi10Ench_112a;
          txi10Ench_115ad = si10Ench_115ad;
          maxi = maxi - txi10Ench_115ad;
          if (maxi < 0) {
            txi10Ench_115ad = txi10Ench_115ad + maxi;
            maxi = 0.0;
          }
          if (txi10Ench_115ad < 0) {
            maxi = 0.0;
            txi10Ench_115ad = Math.max(0, txi10Ench_115ad);
          }
          SI_maxi += txi10Ench_115ad;
          txi10 = Math.min(400000, Math.max(0, aggregateInc - 800000));
          txi10 += si10;
          txi10Ench = si10Ench;
          maxi = maxi - txi10 - txi10Ench;
          if (maxi < 0) {
            txi10 = txi10 + maxi;
            maxi = 0.0;
          }
          if (txi10 < 0) {
            txi10Ench = txi10Ench + txi10;
            maxi = 0.0;
            txi10 = Math.max(0, txi10);
            txi10Ench = Math.max(0, txi10Ench);
          }
          if (txi10 > si10) {
            txi10_SI = Math.min(si10, txi10 - Math.min(400000, Math.max(0, aggregateInc - 800000)));
          }
          SI_maxi += txi10Ench + txi10_SI;
          txi12_5Ench_112a = si12_5Ench_112a;
          maxi = maxi - txi12_5Ench_112a;
          if (maxi < 0) {
            txi12_5Ench_112a = txi12_5Ench_112a + maxi;
            maxi = 0.0;
          }
          if (txi12_5Ench_112a < 0) {
            maxi = 0.0;
            txi12_5Ench_112a = Math.max(0, txi12_5Ench_112a);
          }
          SI_maxi += txi12_5Ench_112a;
          txi12_5Ench_115ad = si12_5Ench_115ad;
          maxi = maxi - txi12_5Ench_115ad;
          if (maxi < 0) {
            txi12_5Ench_115ad = txi12_5Ench_115ad + maxi;
            maxi = 0.0;
          }
          if (txi12_5Ench_115ad < 0) {
            maxi = 0.0;
            txi12_5Ench_115ad = Math.max(0, txi12_5Ench_115ad);
          }
          SI_maxi += txi12_5Ench_115ad;
          txi12_5 += si12_5;
          txi12_5Ench = si12_5Ench;
          maxi = maxi - txi12_5 - txi12_5Ench;
          if (maxi < 0) {
            txi12_5 = txi12_5 + maxi;
            maxi = 0.0;
          }
          if (txi12_5 < 0) {
            txi12_5Ench = txi12_5Ench + txi12_5;
            maxi = 0.0;
            txi12_5 = Math.max(0, txi12_5);
            txi12_5Ench = Math.max(0, txi12_5Ench);
          }
          SI_maxi += txi12_5Ench + txi12_5;
          txi15 = Math.min(400000, Math.max(0, aggregateInc - 1200000));
          txi15 += si15;
          txi15Ench = si15Ench;
          maxi = maxi - txi15 - txi15Ench;
          if (maxi < 0) {
            txi15 = txi15 + maxi;
            maxi = 0.0;
          }
          if (txi15 < 0) {
            txi15Ench = txi15Ench + txi15;
            maxi = 0.0;
            txi15 = Math.max(0, txi15);
            txi15Ench = Math.max(0, txi15Ench);
          }
          if (txi15 > si15) {
            txi15_SI = Math.min(si15, txi15 - Math.min(400000, Math.max(0, aggregateInc - 1200000)));
          }
          SI_maxi += txi15Ench + txi15_SI;
          txi20Ench = si20Ench;
          maxi = maxi - txi20Ench;
          if (maxi < 0) {
            txi20Ench = txi20Ench + maxi;
            maxi = 0.0;
          }
          if (txi20Ench < 0) {
            maxi = 0.0;
            txi20Ench = Math.max(0, txi20Ench);
          }
          txi20Ench_SI = txi20Ench;
          SI_maxi += txi20Ench_SI;
          txi20 = Math.min(400000, Math.max(0, aggregateInc - 1600000));
          txi20 += si20;
          maxi = maxi - txi20;
          if (maxi < 0) {
            txi20 = txi20 + maxi;
            maxi = 0.0;
          }
          if (txi20 < 0) {
            maxi = 0.0;
            txi20 = Math.max(0, txi20);
          }
          if (txi20 > si20) {
            txi20_SI = Math.min(si20, txi20 - Math.min(400000, Math.max(0, aggregateInc - 1600000)));
          }
          SI_maxi += txi20_SI;
          txi25 += Math.min(400000, Math.max(0, aggregateInc - 2000000));
          maxi = maxi - Math.min(400000, Math.max(0, aggregateInc - 2000000));
          if (maxi < 0) {
            maxi = 0.0;
          }
          txi30Ench = si30Ench;
          maxi = maxi - txi30Ench;
          if (maxi < 0) {
            txi30Ench = txi30Ench + maxi;
            maxi = 0.0;
          }
          if (txi30Ench < 0) {
            maxi = 0.0;
            txi30Ench = Math.max(0, txi30Ench);
          }
          SI_maxi += txi30Ench;
          txi30 = Math.max(0, cutoffAggInc - 2400000);
          txi30 += si30;
          maxi = maxi - txi30;
          if (maxi < 0) {
            txi30 = txi30 + maxi;
            maxi = 0.0;
          }
          if (txi30 < 0) {
            maxi = 0.0;
            txi30 = Math.max(0, txi30);
          }
          if (txi30 > si30) {
            SI_maxi += Math.min(si30, txi30 - Math.max(0, cutoffAggInc - 2400000));
          }
          txi50 = si50;
          maxi = maxi - txi50;
          if (maxi < 0) {
            txi50 = txi50 + maxi;
            maxi = 0.0;
          }
          if (txi50 < 0) {
            maxi = 0.0;
            txi50 = Math.max(0, txi50);
          }
          SI_maxi += txi50;
          txi60 = si60;
          maxi = maxi - txi60;
          if (maxi < 0) {
            txi60 = txi60 + maxi;
            maxi = 0.0;
          }
          if (txi60 < 0) {
            maxi = 0.0;
            txi60 = Math.max(0, txi60);
          }
          SI_maxi += txi60;
        }
        if (txi12_5Ench_112a >= 125000) {
          taxbenefit1 = 15625;
        }
        if (txi12_5Ench_112a < 125000 && txi10Ench_112a + txi12_5Ench_112a > 125000) {
          taxbenefit1 = txi12_5Ench_112a * (12.5 / 100);
          taxbenefit2 = (125000 - txi12_5Ench_112a) * (10 / 100);
        }
        if (txi12_5Ench_112a < 125000 && txi10Ench_112a + txi12_5Ench_112a <= 125000) {
          taxbenefit1 = txi12_5Ench_112a * (12.5 / 100);
          taxbenefit2 = txi10Ench_112a * 10 / 100;
        }
        if (txi12_5Ench_115ad >= 125000) {
          taxbenefit3 = 15625;
        }
        if (txi12_5Ench_115ad < 125000 && txi12_5Ench_115ad + txi10Ench_115ad > 125000) {
          taxbenefit3 = txi12_5Ench_115ad * (12.5 / 100);
          taxbenefit4 = (125000 - txi12_5Ench_115ad) * (10 / 100);
        }
        if (txi12_5Ench_115ad < 125000 && txi12_5Ench_115ad + txi10Ench_115ad <= 125000) {
          taxbenefit3 = txi12_5Ench_115ad * (12.5 / 100);
          taxbenefit4 = txi10Ench_115ad * 10 / 100;
        }
        TaxB = txi4 * 4 / 100;
        if (xssr == 1) {
          TaxB += Math.max(0, (txi5 - txi5Normal) * 5 / 100);
        } else {
          TaxB += txi5 * 5 / 100;
        }
        //fmt.Println("\n D111111 txi5  :",txi5)
        //fmt.Println("\n D111111 TaxB  :",TaxB)
        TaxB += txi10 * 10 / 100;
        TaxBEnch += Math.max(0, txi10Ench_112a * 10 / 100 - taxbenefit2);
        TaxBEnch += Math.max(0, txi10Ench_115ad * 10 / 100 - taxbenefit4);
        TaxBEnch += txi10Ench * 10 / 100;
        TaxB += Math.max(0, txi12_5 * (12.5 / 100) - 0);
        // var taxbenefit = 0.0
        // if ((Inc_SI_pti12_5Per2A+Inc_SI_2A+Inc_SI_5ADiiip)<125000) {
        // taxbenefit = Math.min(((Inc_SI_pti12_5Per2A+Inc_SI_2A+Inc_SI_5ADiiip)*(12.5/100)),15625)
        // }
        // if ((Inc_SI_pti12_5Per2A+Inc_SI_2A+Inc_SI_5ADiiip)>=125000){
        // taxbenefit = 15625
        // }          
        TaxBEnch += Math.max(0, txi12_5Ench_112a * (12.5 / 100) - taxbenefit1);
        TaxBEnch += Math.max(0, txi12_5Ench_115ad * (12.5 / 100) - taxbenefit3);
        TaxBEnch += Math.max(0, txi12_5Ench * (12.5 / 100) - this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.TotalExcessTax'));
        TaxB += txi15 * 15 / 100;
        //fmt.Println("\n D111113 txi15  :",txi15)
        //fmt.Println("\n D111113 TaxB  :",TaxB)
        TaxBEnch += txi15Ench * 15 / 100;
        //fmt.Println("\n D111113.1 txi15Ench  :",txi15Ench)
        //fmt.Println("\n D111113.1 TaxBEnch  :",TaxBEnch)
        TaxB += txi20 * 20 / 100;
        //fmt.Println("\n D111114 txi20  :",txi20)
        //fmt.Println("\n D111114 TaxB  :",TaxB)
        TaxBEnch += Math.max(0, txi20Ench * 20 / 100 - excessTaxBE);
        //fmt.Println("\n D111114.1 txi20Ench  :",txi20Ench)
        //fmt.Println("\n D111114.1 TaxBEnch  :",TaxBEnch)
        TaxB += txi25 * 25 / 100;
        //fmt.Println("\n D111114 txi25  :",txi25)
        //fmt.Println("\n D111114 TaxB  :",TaxB)
        TaxB += txi30 * 30 / 100;
        //fmt.Println("\n D111115 txi30  :",txi30)
        //fmt.Println("\n D111115 TaxB  :",TaxB)
        TaxBEnch += txi30Ench * 30 / 100;
        //fmt.Println("\n D111115.1 txi30Ench  :",txi30Ench)
        //fmt.Println("\n D111115.1 TaxBEnch  :",TaxBEnch)
        TaxB += txi50 * 50 / 100;
        //fmt.Println("\n D111116 txi50  :",txi50)
        //fmt.Println("\n D111116 TaxB  :",TaxB)
        TaxB += txi60 * 60 / 100;
        //fmt.Println("\n D111117 txi60  :",txi60)
        //fmt.Println("\n D111117 TaxB  :",TaxB)  
        var TotTaxB = TaxB + TaxBEnch - RebateOnAgri;
        var TaxB_BBE = 0.0;
        TaxB_BBE = txi60 * 60 / 100;
        Inc_OS_Div1ai = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of6') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of3To31Of3') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Dividend22e');
        Inc_OS_Div1aiii = Math.min(this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Upto15Of6') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of3To31Of3'), this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Dividend22f'));
        osBFLA = this.jsonService.getData('ScheduleBFLA.OthSrcExclRaceHorse.IncBFLA.IncOfCurYrAfterSetOffBFLosses');
        if (Math.max(0, maxi1 - Math.min(SI_maxi, TI_totspcl)) > 0) {
          OSSW1 = Math.max(0, maxi1 - Math.min(SI_maxi, TI_totspcl)) + this.jsonService.getData('PartB_TI.NetAgricultureIncomeOrOtherIncomeForRate');
        } else {
          OSSW1 = 0;
        }
        NormalEHInc1 = Math.min(Inc_OS_Div1ai + Inc_OS_Div1aiii, Math.min(osBFLA, OSSW1));
        if (OSSW1 > 0) {
          TXN15per_ratio = NormalEHInc1 / OSSW1;
        }
        if (TaxB - TaxB_BBE > 0) {
          TXN_15per1 = (TaxB - TaxB_BBE) * TXN15per_ratio;
        }
        //surcharge rates for MR:
        var TI_total15perIncome = NormalEHInc1 + si10Ench + si10Ench_112a + si10Ench_115ad + si12_5Ench + si12_5Ench_112a + si12_5Ench_115ad + si15Ench + si20Ench + si30Ench;
        var TI_totalexcl15per1 = maxi1 - TI_total15perIncome;
        if (maxi1 == 50000000 && TI_totalexcl15per1 <= 20000000) {
          SCper_B = 15;
          SC15_perB = 15;
        }
        if (maxi1 == 50000000 && TI_totalexcl15per1 > 20000000) {
          SCper_B = 25;
          SC15_perB = 15;
        }
        if (maxi1 == 20000000) {
          SCper_B = 15;
          SC15_perB = 15;
        }
        if (maxi1 == 10000000) {
          SCper_B = 10;
          SC15_perB = 10;
        }
        if (maxi1 == 5000000) {
          SCper_B = 0;
          SC15_perB = 0;
        }
        //fmt.Println("\n D11 TaxB_BBE  :",TaxB_BBE)
        TotSC_B = (TaxB - TaxB_BBE - TXN_15per1 - RebateOnAgri) * SCper_B / 100 + TaxBEnch * SC15_perB / 100 + TaxB_BBE * 25 / 100 + TXN_15per1 * SC15_perB / 100;
        //fmt.Println("\n D11 TaxB  :",TaxB)
        //fmt.Println("\n D1 SCper_B  :",SCper_B)
        //fmt.Println("\n D1 TaxBEnch  :",TaxBEnch)
        //fmt.Println("\n D1 SC15_perB  :",SC15_perB)
        MR_A = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnRebate') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.Surcharge25ofSIBeforeMarginal') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.SurchargeOnAboveCroreBeforeMarginal');
        //fmt.Println("\n D1 MR_A  :",MR_A) 
        MR_B = TotTaxB + TotSC_B + Math.max(0, TI_total - maxib);
        //fmt.Println("\n D1 TotTaxB  :",TotTaxB)
        //fmt.Println("\n D1 TotSC_B  :",TotSC_B)
        //fmt.Println("\n D1 TI_total  :",TI_total)
        //fmt.Println("\n D1 maxib  :",maxib)
        //fmt.Println("\n D1 MR_B  :",MR_B)
        var MR = 0.0;
        MR = Math.max(0, MR_A - MR_B);
        //fmt.Println("\n D1 MR     :",MR)
        var SCafterMR = 0.0;
        //SCafterMR = Math.max(0,(this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.Surcharge25ofSIBeforeMarginal') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.SurchargeOnAboveCroreBeforeMarginal') ) - MR )
        SCafterMR = Math.max(0, 0 + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.SurchargeOnAboveCroreBeforeMarginal') - MR);
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(SCafterMR, 0);
      },
"PartB_TTI.ComputationOfTaxLiability.SurchargeOnAboveCroreBeforeMarginal": elem => {
        var SC_rate = 0.0;
        var SC_rate_15per = 0.0;
        var TI_total = this.jsonService.getData('PartB_TI.TotalIncome');
        var TI_totspcl = this.jsonService.getData('PartB_TI.IncChargeableTaxSplRates');
        var TI_totalexcl15per = 0.0;
        var TXN_normal = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnRebate') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtSpecialRates');
        var TI_15per = 0.0;
        var TXN15per_ratio = 0.0;
        var TXN_15per = 0.0;
        var TXN_15per1 = 0.0;
        var Inc_SI_pti10Per2A = 0.0;
        var Inc_OS_Div1ai = 0.0;
        var osBFLA = 0.0;
        var OSSW1 = 0.0;
        var NormalEHInc = 0.0;
        var Tax_BBE = 0.0;
        var SC_Normal = 0.0;
        var SC_15per = 0.0;
        var Tax_SI_DTAAOS = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arrysi = tempElem1;
            if (arrysi.SecCode == "DTAAOS") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_DTAAOS += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_DTAASTCG = 0.0;
        var tempArr2 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var arrysi = tempElem2;
            if (arrysi.SecCode == "DTAASTCG") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_DTAASTCG += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_DTAALTCG = 0.0;
        var tempArr3 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr3 != undefined) {
          for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
            var tempElem3 = tempArr3[itQ3];
            var arrysi = tempElem3;
            if (arrysi.SecCode == "DTAALTCG") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_DTAALTCG += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Inc_SI_BBE = 0.0;
        var tempArr4 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr4 != undefined) {
          for (let itQ4 = 0; itQ4 < tempArr4.length; itQ4++) {
            var tempElem4 = tempArr4[itQ4];
            var arrysi = tempElem4;
            if (arrysi.SecCode == "5BBE") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_BBE += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_ptiBBE = 0.0;
        var tempArr5 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr5 != undefined) {
          for (let itQ5 = 0; itQ5 < tempArr5.length; itQ5++) {
            var tempElem5 = tempArr5[itQ5];
            var arrysi = tempElem5;
            if (arrysi.SecCode == "PTI_5BBE") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_ptiBBE += arrysi.SplRateInc;
              }
            }
          }
        }
        var Tax_SI_BBE = 0.0;
        var tempArr6 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr6 != undefined) {
          for (let itQ6 = 0; itQ6 < tempArr6.length; itQ6++) {
            var tempElem6 = tempArr6[itQ6];
            var arrysi = tempElem6;
            if (arrysi.SecCode == "5BBE") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_BBE += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_ptiBBE = 0.0;
        var tempArr7 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr7 != undefined) {
          for (let itQ7 = 0; itQ7 < tempArr7.length; itQ7++) {
            var tempElem7 = tempArr7[itQ7];
            var arrysi = tempElem7;
            if (arrysi.SecCode == "PTI_5BBE") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_ptiBBE += arrysi.SplRateIncTax;
              }
            }
          }
        }
        //var TI_BBE = 0.0
        //var SC_BBE = 0.0
        //TI_BBE = Inc_SI_BBE + Inc_SI_ptiBBE
        Tax_BBE = Tax_SI_BBE + Tax_SI_ptiBBE;
        //SC_BBE = (0.25 * Tax_BBE)
        var Inc_OS_Div1aiii = 0.0;
        Inc_OS_Div1ai = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of6') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of3To31Of3') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Dividend22e');
        Inc_OS_Div1aiii = Math.min(this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Upto15Of6') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of3To31Of3'), this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Dividend22f'));
        osBFLA = this.jsonService.getData('ScheduleBFLA.OthSrcExclRaceHorse.IncBFLA.IncOfCurYrAfterSetOffBFLosses');
        if (Math.max(0, TI_total - TI_totspcl) > 0) {
          OSSW1 = Math.max(0, TI_total - TI_totspcl) + this.jsonService.getData('PartB_TI.NetAgricultureIncomeOrOtherIncomeForRate');
        } else {
          OSSW1 = 0;
        }
        NormalEHInc = Math.min(Inc_OS_Div1ai + Inc_OS_Div1aiii, Math.min(osBFLA, OSSW1));
        if (OSSW1 > 0) {
          TXN15per_ratio = NormalEHInc / OSSW1;
        }
        if (TXN_normal > 0) {
          TXN_15per1 = TXN_normal * TXN15per_ratio;
        }
        var Inc_SI_pti10Per = 0.0;
        var Inc_SI_1A = 0.0;
        var tempArr8 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr8 != undefined) {
          for (let itQ8 = 0; itQ8 < tempArr8.length; itQ8++) {
            var tempElem8 = tempArr8[itQ8];
            var arrysi = tempElem8;
            if (arrysi.SecCode == "1A") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_1A += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_2A = 0.0;
        var tempArr9 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr9 != undefined) {
          for (let itQ9 = 0; itQ9 < tempArr9.length; itQ9++) {
            var tempElem9 = tempArr9[itQ9];
            var arrysi = tempElem9;
            if (arrysi.SecCode == "2A") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_2A += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_21 = 0.0;
        var tempArr10 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr10 != undefined) {
          for (let itQ10 = 0; itQ10 < tempArr10.length; itQ10++) {
            var tempElem10 = tempArr10[itQ10];
            var arrysi = tempElem10;
            if (arrysi.SecCode == "21") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_21 += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_pti20P = 0.0;
        var Inc_SI_21ciii = 0.0;
        var tempArr11 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr11 != undefined) {
          for (let itQ11 = 0; itQ11 < tempArr11.length; itQ11++) {
            var tempElem11 = tempArr11[itQ11];
            var arrysi = tempElem11;
            if (arrysi.SecCode == "21ciii") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_21ciii += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_5AC1c = 0.0;
        var tempArr12 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr12 != undefined) {
          for (let itQ12 = 0; itQ12 < tempArr12.length; itQ12++) {
            var tempElem12 = tempArr12[itQ12];
            var arrysi = tempElem12;
            if (arrysi.SecCode == "5AC1c") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5AC1c += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_5Eb = 0.0;
        var tempArr13 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr13 != undefined) {
          for (let itQ13 = 0; itQ13 < tempArr13.length; itQ13++) {
            var tempElem13 = tempArr13[itQ13];
            var arrysi = tempElem13;
            if (arrysi.SecCode == "5Eb") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5Eb += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_22 = 0.0;
        var tempArr14 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr14 != undefined) {
          for (let itQ14 = 0; itQ14 < tempArr14.length; itQ14++) {
            var tempElem14 = tempArr14[itQ14];
            var arrysi = tempElem14;
            if (arrysi.SecCode == "22") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_22 += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_5ACA1b = 0.0;
        var tempArr15 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr15 != undefined) {
          for (let itQ15 = 0; itQ15 < tempArr15.length; itQ15++) {
            var tempElem15 = tempArr15[itQ15];
            var arrysi = tempElem15;
            if (arrysi.SecCode == "5ACA1b") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5ACA1b += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_5Ea = 0.0;
        var tempArr16 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr16 != undefined) {
          for (let itQ16 = 0; itQ16 < tempArr16.length; itQ16++) {
            var tempElem16 = tempArr16[itQ16];
            var arrysi = tempElem16;
            if (arrysi.SecCode == "5Ea") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5Ea += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_pti30Per = 0.0;
        var tempArr17 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr17 != undefined) {
          for (let itQ17 = 0; itQ17 < tempArr17.length; itQ17++) {
            var tempElem17 = tempArr17[itQ17];
            var arrysi = tempElem17;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "PTI_STCG30P") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_pti30Per += arrysi.SplRateInc;
              }
              //}
            }
          }
        }
        var Inc_SI_5ADii = 0.0;
        var tempArr18 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr18 != undefined) {
          for (let itQ18 = 0; itQ18 < tempArr18.length; itQ18++) {
            var tempElem18 = tempArr18[itQ18];
            var arrysi = tempElem18;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "5ADii") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5ADii += arrysi.SplRateInc;
              }
              //}
            }
          }
        }
        var Inc_SI_pti15Per = 0.0;
        var Inc_SI_5AD1biip = 0.0;
        var Inc_SI_5ADiii = 0.0;
        var tempArr19 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr19 != undefined) {
          for (let itQ19 = 0; itQ19 < tempArr19.length; itQ19++) {
            var tempElem19 = tempArr19[itQ19];
            var arrysi = tempElem19;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "5ADiii") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5ADiii += arrysi.SplRateInc;
              }
              //}
            }
          }
        }
        var Inc_SI_5ADiiip = 0.0;
        var tempArr20 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr20 != undefined) {
          for (let itQ20 = 0; itQ20 < tempArr20.length; itQ20++) {
            var tempElem20 = tempArr20[itQ20];
            var arrysi = tempElem20;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "5ADiiiP") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5ADiiip += arrysi.SplRateInc;
              }
              //}
            }
          }
        }
        var Inc_SI_5AD1iDiv = 0.0;
        var tempArr21 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr21 != undefined) {
          for (let itQ21 = 0; itQ21 < tempArr21.length; itQ21++) {
            var tempElem21 = tempArr21[itQ21];
            var arrysi = tempElem21;
            if (arrysi.SecCode == "5AD1iDiv") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5AD1iDiv += arrysi.SplRateInc;
              }
            }
          }
        }
        var Inc_SI_pti5AD1iDiv = 0.0;
        var tempArr22 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr22 != undefined) {
          for (let itQ22 = 0; itQ22 < tempArr22.length; itQ22++) {
            var tempElem22 = tempArr22[itQ22];
            var arrysi = tempElem22;
            if (arrysi.SecCode == "PTI_5AD1iDiv") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_pti5AD1iDiv += arrysi.SplRateInc;
              }
            }
          }
        }
        var Tax_SI_pti10Per2A = 0.0;
        var Tax_SI_pti10Per = 0.0;
        var Tax_SI_1A = 0.0;
        var tempArr23 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr23 != undefined) {
          for (let itQ23 = 0; itQ23 < tempArr23.length; itQ23++) {
            var tempElem23 = tempArr23[itQ23];
            var arrysi = tempElem23;
            if (arrysi.SecCode == "1A") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_1A += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_2A = 0.0;
        var tempArr24 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr24 != undefined) {
          for (let itQ24 = 0; itQ24 < tempArr24.length; itQ24++) {
            var tempElem24 = tempArr24[itQ24];
            var arrysi = tempElem24;
            if (arrysi.SecCode == "2A") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_2A += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_21 = 0.0;
        var tempArr25 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr25 != undefined) {
          for (let itQ25 = 0; itQ25 < tempArr25.length; itQ25++) {
            var tempElem25 = tempArr25[itQ25];
            var arrysi = tempElem25;
            if (arrysi.SecCode == "21") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_21 += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_pti20P = 0.0;
        var Tax_SI_21ciii = 0.0;
        var tempArr26 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr26 != undefined) {
          for (let itQ26 = 0; itQ26 < tempArr26.length; itQ26++) {
            var tempElem26 = tempArr26[itQ26];
            var arrysi = tempElem26;
            if (arrysi.SecCode == "21ciii") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_21ciii += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_5AC1c = 0.0;
        var tempArr27 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr27 != undefined) {
          for (let itQ27 = 0; itQ27 < tempArr27.length; itQ27++) {
            var tempElem27 = tempArr27[itQ27];
            var arrysi = tempElem27;
            if (arrysi.SecCode == "5AC1c") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_5AC1c += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_5Eb = 0.0;
        var tempArr28 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr28 != undefined) {
          for (let itQ28 = 0; itQ28 < tempArr28.length; itQ28++) {
            var tempElem28 = tempArr28[itQ28];
            var arrysi = tempElem28;
            if (arrysi.SecCode == "5Eb") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_5Eb += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_22 = 0.0;
        var tempArr29 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr29 != undefined) {
          for (let itQ29 = 0; itQ29 < tempArr29.length; itQ29++) {
            var tempElem29 = tempArr29[itQ29];
            var arrysi = tempElem29;
            if (arrysi.SecCode == "22") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_22 += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_5ACA1b = 0.0;
        var tempArr30 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr30 != undefined) {
          for (let itQ30 = 0; itQ30 < tempArr30.length; itQ30++) {
            var tempElem30 = tempArr30[itQ30];
            var arrysi = tempElem30;
            if (arrysi.SecCode == "5ACA1b") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_5ACA1b += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_5Ea = 0.0;
        var tempArr31 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr31 != undefined) {
          for (let itQ31 = 0; itQ31 < tempArr31.length; itQ31++) {
            var tempElem31 = tempArr31[itQ31];
            var arrysi = tempElem31;
            if (arrysi.SecCode == "5Ea") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_5Ea += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_pti30Per = 0.0;
        var tempArr32 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr32 != undefined) {
          for (let itQ32 = 0; itQ32 < tempArr32.length; itQ32++) {
            var tempElem32 = tempArr32[itQ32];
            var arrysi = tempElem32;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "PTI_STCG30P") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_pti30Per += arrysi.SplRateIncTax;
              }
              //}
            }
          }
        }
        var Tax_SI_5ADii = 0.0;
        var tempArr33 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr33 != undefined) {
          for (let itQ33 = 0; itQ33 < tempArr33.length; itQ33++) {
            var tempElem33 = tempArr33[itQ33];
            var arrysi = tempElem33;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "5ADii") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_5ADii += arrysi.SplRateIncTax;
              }
              //}
            }
          }
        }
        var Tax_SI_pti15Per = 0.0;
        var Tax_SI_5AD1biip = 0.0;
        var tempArr34 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr34 != undefined) {
          for (let itQ34 = 0; itQ34 < tempArr34.length; itQ34++) {
            var tempElem34 = tempArr34[itQ34];
            var arrysi = tempElem34;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "5AD1biip") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_5AD1biip += arrysi.SplRateIncTax;
              }
              //}
            }
          }
        }
        var Tax_SI_5ADiii = 0.0;
        var tempArr35 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr35 != undefined) {
          for (let itQ35 = 0; itQ35 < tempArr35.length; itQ35++) {
            var tempElem35 = tempArr35[itQ35];
            var arrysi = tempElem35;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "5ADiii") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_5ADiii += arrysi.SplRateIncTax;
              }
              //}
            }
          }
        }
        var Tax_SI_5ADiiip = 0.0;
        var tempArr36 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr36 != undefined) {
          for (let itQ36 = 0; itQ36 < tempArr36.length; itQ36++) {
            var tempElem36 = tempArr36[itQ36];
            var arrysi = tempElem36;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "5ADiiiP") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_5ADiiip += arrysi.SplRateIncTax;
              }
              //}
            }
          }
        }
        var Tax_SI_5AD1iDiv = 0.0;
        var tempArr37 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr37 != undefined) {
          for (let itQ37 = 0; itQ37 < tempArr37.length; itQ37++) {
            var tempElem37 = tempArr37[itQ37];
            var arrysi = tempElem37;
            if (arrysi.SecCode == "5AD1iDiv") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_5AD1iDiv += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_pti5AD1iDiv = 0.0;
        var tempArr38 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr38 != undefined) {
          for (let itQ38 = 0; itQ38 < tempArr38.length; itQ38++) {
            var tempElem38 = tempArr38[itQ38];
            var arrysi = tempElem38;
            if (arrysi.SecCode == "PTI_5AD1iDiv") {
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_pti5AD1iDiv += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Tax_SI_1ABE = 0.0;
        var Inc_SI_1ABE = 0.0;
        var Tax_SI_5AD1biipBE = 0.0;
        var Inc_SI_5AD1biipBE = 0.0;
        var Inc_SI_2ABE = 0.0;
        var Tax_SI_2ABE = 0.0;
        var Inc_SI_5ADiiipBE = 0.0;
        var Tax_SI_5ADiiipBE = 0.0;
        var Inc_SI_pti12_5Per2A = 0.0;
        var Tax_SI_pti12_5Per2A = 0.0;
        var tempArr39 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr39 != undefined) {
          for (let itQ39 = 0; itQ39 < tempArr39.length; itQ39++) {
            var tempElem39 = tempArr39[itQ39];
            var arrysi = tempElem39;
            if (arrysi.SecCode == "PTI_LTCG12_5P112A") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_pti12_5Per2A += arrysi.SplRateInc;
              }
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_pti12_5Per2A += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Inc_SI_pti20Per = 0.0;
        var Tax_SI_pti20Per = 0.0;
        var tempArr40 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr40 != undefined) {
          for (let itQ40 = 0; itQ40 < tempArr40.length; itQ40++) {
            var tempElem40 = tempArr40[itQ40];
            var arrysi = tempElem40;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "PTI_STCG20P") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_pti20Per += arrysi.SplRateInc;
              }
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_pti20Per += arrysi.SplRateIncTax;
              }
              //}
            }
          }
        }
        var Inc_SI_5AD1i = 0.0;
        var Tax_SI_5AD1i = 0.0;
        var tempArr41 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr41 != undefined) {
          for (let itQ41 = 0; itQ41 < tempArr41.length; itQ41++) {
            var tempElem41 = tempArr41[itQ41];
            var arrysi = tempElem41;
            //if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI"){
            if (arrysi.SecCode == "5AD1i") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_5AD1i += arrysi.SplRateInc;
              }
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_5AD1i += arrysi.SplRateIncTax;
              }
              //}
            }
          }
        }
        var Inc_SI_22BE = 0.0;
        var Tax_SI_22BE = 0.0;
        var Inc_SI_21ciiiBE = 0.0;
        var Tax_SI_21ciiiBE = 0.0;
        var Inc_SI_21BE = 0.0;
        var Tax_SI_21BE = 0.0;
        var Inc_SI_5AC1cBE = 0.0;
        var Tax_SI_5AC1cBE = 0.0;
        var Inc_SI_pti12_5Per = 0.0;
        var Tax_SI_pti12_5Per = 0.0;
        var tempArr42 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr42 != undefined) {
          for (let itQ42 = 0; itQ42 < tempArr42.length; itQ42++) {
            var tempElem42 = tempArr42[itQ42];
            var arrysi = tempElem42;
            if (arrysi.SecCode == "PTI_LTCG12_5P") {
              if (this.jsonService.checkProperty(arrysi, "SplRateInc")) {
                Inc_SI_pti12_5Per += arrysi.SplRateInc;
              }
              if (this.jsonService.checkProperty(arrysi, "SplRateIncTax")) {
                Tax_SI_pti12_5Per += arrysi.SplRateIncTax;
              }
            }
          }
        }
        var Inc_SI_5EbBE = 0.0;
        var Tax_SI_5EbBE = 0.0;
        var Inc_SI_5ACA1bBE = 0.0;
        var Tax_SI_5ACA1bBE = 0.0;
        TI_15per = Inc_SI_1A + Inc_SI_1ABE + Inc_SI_2ABE + Inc_SI_2A + Inc_SI_5ADii + Inc_SI_5AD1biip + Inc_SI_5AD1biipBE + Inc_SI_5ADiiip + Inc_SI_5ADiiipBE + Inc_SI_5ADiii + Inc_SI_pti30Per + Inc_SI_pti10Per2A + Inc_SI_pti12_5Per2A + Inc_SI_pti15Per + Inc_SI_pti20Per + Inc_SI_5AD1iDiv + Inc_SI_pti5AD1iDiv + Inc_SI_22 + Inc_SI_22BE + Inc_SI_21ciii + Inc_SI_21ciiiBE + Inc_SI_pti20P + Inc_SI_21 + Inc_SI_21BE + NormalEHInc;
        TI_totalexcl15per = Math.max(0, TI_total - TI_15per);
        if (TI_total > 5000000 && TI_total <= 10000000) {
          SC_rate = 0.1;
          SC_rate_15per = 0.1;
        }
        if (TI_total > 10000000 && TI_total <= 20000000) {
          SC_rate = 0.15;
          SC_rate_15per = 0.15;
        }
        if (TI_total > 20000000 && TI_total <= 50000000 && TI_totalexcl15per > 20000000) {
          SC_rate = 0.25;
          SC_rate_15per = 0.15;
        }
        if (TI_total > 20000000 && TI_total <= 50000000 && TI_totalexcl15per <= 20000000) {
          SC_rate = 0.15;
          SC_rate_15per = 0.15;
        }
        if (TI_total > 50000000 && TI_totalexcl15per > 50000000) {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
            SC_rate = 0.25;
            SC_rate_15per = 0.15;
          } else {
            SC_rate = 0.37;
            SC_rate_15per = 0.15;
          }
        }
        if (TI_total > 50000000 && TI_totalexcl15per <= 20000000) {
          SC_rate = 0.15;
          SC_rate_15per = 0.15;
        }
        if (TI_total > 50000000 && TI_totalexcl15per > 20000000 && TI_totalexcl15per <= 50000000) {
          SC_rate = 0.25;
          SC_rate_15per = 0.15;
        }
        var capDiv = TXN_15per = Tax_SI_1ABE + Tax_SI_1A + Tax_SI_2A + Tax_SI_2ABE + Tax_SI_5ADii + Tax_SI_5AD1biipBE + Tax_SI_5AD1biip + Tax_SI_5ADiiip + Tax_SI_5ADiiipBE + Tax_SI_5ADiii + Tax_SI_pti30Per + Tax_SI_pti10Per2A + Tax_SI_pti12_5Per2A + Tax_SI_pti15Per + Tax_SI_pti20Per + Tax_SI_5AD1iDiv + Tax_SI_pti5AD1iDiv + Tax_SI_22 + Tax_SI_22BE + Tax_SI_21ciii + Tax_SI_21ciiiBE + Tax_SI_pti20P + Tax_SI_21 + Tax_SI_21BE + TXN_15per1;
        SC_15per = TXN_15per * SC_rate_15per;
        var dot = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnRebate') - Tax_BBE - Tax_SI_DTAAOS - Tax_SI_DTAASTCG - Tax_SI_DTAALTCG - TXN_15per;
        SC_Normal = dot * SC_rate;
        var SC_NetNormal = 0.0;
        SC_NetNormal = SC_15per + SC_Normal;
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(SC_NetNormal, 0);
      },
"PartB_TTI.ComputationOfTaxLiability.TaxPayAfterCreditUs115JD": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.GrossTaxPay.TaxInc17') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.GrossTaxPay.TaxDeferredPayableCY') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.CreditUS115JD'));
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.TaxPayableOnRebate": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxPayableOnTotInc') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.Rebate87A'));
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.RebateOnAgriInc": elem => {
        var Rebt_agri = 0.0;
        var DefAgriRebate = 0.0;
        var xssr = 0;
        var xsr = 0;
        var xnr = 0;
        xssr = xssr * 1;
        xsr = xsr * 1;
        xnr = xnr * 1;
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1966-04-01") > 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1946-04-01") > 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        var status = this.jsonService.getData('PartA_GEN1.PersonalInfo.Status');
        var res = this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus');
        var exemption = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          exemption = 250000;
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              exemption = 500000;
            } else if (xsr == 1) {
              exemption = 300000;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          exemption = 400000;
        }
        // fmt.Println("\n exemption  :",exemption)
        var Tax_Normal = 0.0;
        var TotalIncome = this.jsonService.getData('PartB_TI.TotalIncome');
        var SiIncome = this.jsonService.getData('PartB_TI.IncChargeableTaxSplRates');
        var taxableamount = Math.max(0, TotalIncome - SiIncome);
        if (taxableamount > exemption) {
          var aggregateInc = this.jsonService.getData('PartB_TI.NetAgricultureIncomeOrOtherIncomeForRate') + exemption;
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
            Tax_Normal = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            if (status == "I" && (res == "RES" || res == "NOR")) {
              if (xssr == 1) {
                Tax_Normal = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
              } else if (xsr == 1) {
                Tax_Normal = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
              }
            }
          }
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
            Tax_Normal = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
          }
        }
        // fmt.Println("\n 1 Tax_Normal  :",Tax_Normal)
        Rebt_agri = Math.max(0, Tax_Normal - DefAgriRebate);
        return Rebt_agri;
      },
"PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtNormalRatesOnAggrInc": elem => {
        var xssr = 0;
        var xsr = 0;
        var xnr = 0;
        xssr = xssr * 1;
        xsr = xsr * 1;
        xnr = xnr * 1;
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1966-04-01") > 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1946-04-01") > 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        var txn = 0.0;
        var status = this.jsonService.getData('PartA_GEN1.PersonalInfo.Status');
        var res = this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus');
        var aggregateInc = this.jsonService.getData('PartB_TI.AggregateIncome');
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
        txn = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(txn, 0);
        return txn;
      },
"PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtSpecialRates": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleSI.TotSplRateIncTax');
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxPayableOnTotInc": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtNormalRatesOnAggrInc') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.TaxAtSpecialRates') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxPayableOnTI.RebateOnAgriInc'));
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.TaxRelief.Section89": elem => {
        var sum = 0.0;
        if (parseFloat(elem.value) > 0) {} else {
          return sum;
        }
      },
"PartB_TTI.ComputationOfTaxLiability.TaxRelief.Section90": elem => {
        var sumTR = 0.0;
        sumTR = this.jsonService.getData('ScheduleTR1.TaxReliefOutsideIndiaDTAA');
        return sumTR;
      },
"PartB_TTI.ComputationOfTaxLiability.TaxRelief.Section91": elem => {
        var sumTR = 0.0;
        sumTR = this.jsonService.getData('ScheduleTR1.TaxReliefOutsideIndiaNotDTAA');
        return sumTR;
      },
"PartB_TTI.ComputationOfTaxLiability.TaxRelief.TotTaxRelief": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.Section89') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.Section90') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.Section91');
        return sum;
      },
"PartB_TTI.ComputationOfTaxLiability.TotalSurcharge": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.Surcharge25ofSI') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.SurchargeOnAboveCrore'));
        return sum;
      },
"PartB_TTI.HealthEduCess": elem => {
        var sum = 0.0;
        sum = 0.04 * (this.jsonService.getData('PartB_TTI.TaxPayDeemedTotIncUs115JC') + this.jsonService.getData('PartB_TTI.Surcharge'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"PartB_TTI.Refund.BankAccountDtls.AddtnlBankDetails.BankName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("ifsc", this.jsonService.getData('PartB_TTI.Refund.BankAccountDtls.AddtnlBankDetails.' + selfIndex.toString() + '.IFSCCode'));
      },
"PartB_TTI.Refund.BankAccountDtls.BankDtlsFlag": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "RES" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NOR") {
          return "Y";
        }
      },
"PartB_TTI.Refund.RefundDue": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TotalTaxesPaid') - this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.AggregateTaxInterestLiability'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, -1);
      },
"PartB_TTI.Surcharge": elem => {
        var SC_Deemed = 0.0;
        var Mat3a50L = 0.0;
        var Mat3b50L = 0.0;
        var Mat3aNew50L = 0.0;
        var Mat3bNew50L = 0.0;
        Mat3a50L = this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC');
        Mat3b50L = Math.max(0, 5000000 - Mat3a50L);
        Mat3aNew50L = Mat3a50L;
        if (Mat3a50L < 0) {
          Mat3aNew50L = 0.0;
        }
        if (Mat3b50L < 0) {
          Mat3aNew50L = Mat3a50L + Mat3b50L;
        }
        Mat3aNew50L = 5000000 * 18.5 / 100;
        //Mat3aNew50L = Mat3aNew50L * 18.5/100
        // fmt.Println("\n Mat3aNew50L  :",Mat3aNew50L)
        Mat3bNew50L = Mat3b50L;
        if (Mat3b50L < 0) {
          Mat3bNew50L = 0.0;
        }
        if (Mat3a50L < 0) {
          Mat3bNew50L = Mat3a50L + Mat3b50L;
        }
        Mat3bNew50L = Mat3bNew50L * 18.5 / 100;
        // fmt.Println("\n Mat3bNew50L  :",Mat3bNew50L)
        var Mat3a1cr = 0.0;
        var Mat3b1cr = 0.0;
        var Mat3aNew1cr = 0.0;
        var Mat3bNew1cr = 0.0;
        Mat3a1cr = this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC');
        Mat3b1cr = Math.max(0, 10000000 - Mat3a1cr);
        Mat3aNew1cr = Mat3a1cr;
        if (Mat3a1cr < 0) {
          Mat3aNew1cr = 0.0;
        }
        if (Mat3b1cr < 0) {
          Mat3aNew1cr = Mat3a1cr + Mat3b1cr;
        }
        Mat3aNew1cr = 10000000 * 18.5 / 100;
        //Mat3aNew1cr = Mat3aNew1cr * 18.5/100
        // fmt.Println("\n Mat3aNew1cr  :",Mat3aNew1cr)
        Mat3bNew1cr = Mat3b1cr;
        if (Mat3b1cr < 0) {
          Mat3bNew1cr = 0.0;
        }
        if (Mat3a1cr < 0) {
          Mat3bNew1cr = Mat3a1cr + Mat3b1cr;
        }
        Mat3bNew1cr = Mat3bNew1cr * 18.5 / 100;
        // fmt.Println("\n Mat3bNew1cr  :",Mat3bNew1cr)
        var Mat3a2cr = 0.0;
        var Mat3b2cr = 0.0;
        var Mat3aNew2cr = 0.0;
        var Mat3bNew2cr = 0.0;
        Mat3a2cr = this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC');
        Mat3b2cr = Math.max(0, 20000000 - Mat3a2cr);
        Mat3aNew2cr = Mat3a2cr;
        if (Mat3a2cr < 0) {
          Mat3aNew2cr = 0.0;
        }
        if (Mat3b2cr < 0) {
          Mat3aNew2cr = Mat3a2cr + Mat3b2cr;
        }
        Mat3aNew2cr = 20000000 * 18.5 / 100;
        //Mat3aNew2cr = Mat3aNew2cr * 18.5/100
        // fmt.Println("\n Mat3aNew2cr  :",Mat3aNew2cr)
        Mat3bNew2cr = Mat3b2cr;
        if (Mat3b2cr < 0) {
          Mat3bNew2cr = 0.0;
        }
        if (Mat3a2cr < 0) {
          Mat3bNew2cr = Mat3a2cr + Mat3b2cr;
        }
        Mat3bNew2cr = Mat3bNew2cr * 18.5 / 100;
        // fmt.Println("\n Mat3bNew2cr  :",Mat3bNew2cr)
        var Mat3a5cr = 0.0;
        var Mat3b5cr = 0.0;
        var Mat3aNew5cr = 0.0;
        var Mat3bNew5cr = 0.0;
        Mat3a5cr = this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC');
        Mat3b5cr = Math.max(0, 50000000 - Mat3a5cr);
        Mat3aNew5cr = Mat3a5cr;
        if (Mat3a5cr < 0) {
          Mat3aNew5cr = 0.0;
        }
        if (Mat3b5cr < 0) {
          Mat3aNew5cr = Mat3a5cr + Mat3b5cr;
        }
        Mat3aNew5cr = 50000000 * 18.5 / 100;
        //Mat3aNew5cr = Mat3aNew5cr * 18.5/100
        // fmt.Println("\n Mat3aNew5cr  :",Mat3aNew5cr)
        Mat3bNew5cr = Mat3b5cr;
        if (Mat3b5cr < 0) {
          Mat3bNew5cr = 0.0;
        }
        if (Mat3a5cr < 0) {
          Mat3bNew5cr = Mat3a5cr + Mat3b5cr;
        }
        Mat3bNew5cr = Mat3bNew5cr * 18.5 / 100;
        // fmt.Println("\n Mat3bNew5cr  :",Mat3bNew5cr)
        var AMTBTax_50L = 0.0;
        var AMTBTax_1cr = 0.0;
        var AMTBTax_2cr = 0.0;
        var AMTBTax_5cr = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y" && (this.jsonService.getData('ScheduleAMT.DeductionClaimUndrAnySec') <= 0 || this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') <= 2000000)) {
          AMTBTax_50L = 0.0;
        } else {
          AMTBTax_50L = Mat3aNew50L + Mat3bNew50L;
        }
        // fmt.Println("\n AMTBTax_50L  :",AMTBTax_50L)
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y" && (this.jsonService.getData('ScheduleAMT.DeductionClaimUndrAnySec') <= 0 || this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') <= 2000000)) {
          AMTBTax_1cr = 0.0;
        } else {
          AMTBTax_1cr = Mat3aNew1cr + Mat3bNew1cr;
        }
        // fmt.Println("\n AMTBTax_1cr  :",AMTBTax_1cr)
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y" && (this.jsonService.getData('ScheduleAMT.DeductionClaimUndrAnySec') <= 0 || this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') <= 2000000)) {
          AMTBTax_2cr = 0.0;
        } else {
          AMTBTax_2cr = Mat3aNew2cr + Mat3bNew2cr;
        }
        // fmt.Println("\n AMTBTax_2cr  :",AMTBTax_2cr)
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y" && (this.jsonService.getData('ScheduleAMT.DeductionClaimUndrAnySec') <= 0 || this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') <= 2000000)) {
          AMTBTax_5cr = 0.0;
        } else {
          AMTBTax_5cr = Mat3aNew5cr + Mat3bNew5cr;
        }
        // fmt.Println("\n AMTBTax_5cr  :",AMTBTax_5cr)
        var SC_1CR = 0.0;
        var Tax_AMT_1a = 0.0;
        Tax_AMT_1a = this.jsonService.getData('PartB_TTI.TaxPayDeemedTotIncUs115JC');
        var AMT_tempSurcharge_1cr = 0.0;
        AMT_tempSurcharge_1cr = Tax_AMT_1a * 0.15;
        var AMTIncm = 0.0;
        AMTIncm = this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC');
        if (AMTIncm <= 10000000) {
          AMT_tempSurcharge_1cr = 0.0;
        }
        var taxOnCutOffInc = 0.0;
        taxOnCutOffInc = AMTBTax_1cr * 1.1;
        var AMT_extraInc = 0.0;
        AMT_extraInc = this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') - 10000000;
        var MR_Deemed = 0.0;
        MR_Deemed = Math.max(Tax_AMT_1a + AMT_tempSurcharge_1cr - (taxOnCutOffInc + AMT_extraInc), 0);
        if (Tax_AMT_1a + AMT_tempSurcharge_1cr > taxOnCutOffInc + AMT_extraInc) {
          SC_1CR = AMT_tempSurcharge_1cr - MR_Deemed;
        } else {
          SC_1CR = AMT_tempSurcharge_1cr;
        }
        // fmt.Println("\n SC_1CR  :",SC_1CR)
        var SC_2CR = 0.0;
        var AMT_tempSurcharge_2cr = 0.0;
        AMT_tempSurcharge_2cr = Tax_AMT_1a * 0.25;
        if (AMTIncm <= 20000000) {
          AMT_tempSurcharge_2cr = 0.0;
        }
        taxOnCutOffInc = AMTBTax_2cr * 1.15;
        AMT_extraInc = this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') - 20000000;
        MR_Deemed = Math.max(Tax_AMT_1a + AMT_tempSurcharge_2cr - (taxOnCutOffInc + AMT_extraInc), 0);
        if (Tax_AMT_1a + AMT_tempSurcharge_2cr > taxOnCutOffInc + AMT_extraInc) {
          SC_2CR = Math.max(0, AMT_tempSurcharge_2cr - MR_Deemed);
        } else {
          SC_2CR = AMT_tempSurcharge_2cr;
        }
        // fmt.Println("\n SC_2CR  :",SC_2CR)
        var SC_5CR = 0.0;
        var AMT_tempSurcharge_5cr = 0.0;
        AMT_tempSurcharge_5cr = Tax_AMT_1a * 0.37;
        if (AMTIncm <= 50000000) {
          AMT_tempSurcharge_5cr = 0.0;
        }
        taxOnCutOffInc = AMTBTax_5cr * 1.25;
        AMT_extraInc = this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') - 50000000;
        MR_Deemed = Math.max(Tax_AMT_1a + AMT_tempSurcharge_5cr - (taxOnCutOffInc + AMT_extraInc), 0);
        if (Tax_AMT_1a + AMT_tempSurcharge_5cr > taxOnCutOffInc + AMT_extraInc) {
          SC_5CR = Math.max(0, AMT_tempSurcharge_5cr - MR_Deemed);
        } else {
          SC_5CR = AMT_tempSurcharge_5cr;
        }
        // fmt.Println("\n SC_5CR  :",SC_5CR)
        var SC_50L = 0.0;
        var AMT_tempSurcharge_50L = 0.0;
        AMT_tempSurcharge_50L = Tax_AMT_1a * 0.1;
        if (AMTIncm <= 5000000) {
          AMT_tempSurcharge_50L = 0.0;
        }
        taxOnCutOffInc = AMTBTax_50L;
        AMT_extraInc = this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') - 5000000;
        MR_Deemed = Math.max(Tax_AMT_1a + AMT_tempSurcharge_50L - (taxOnCutOffInc + AMT_extraInc), 0);
        if (Tax_AMT_1a + AMT_tempSurcharge_50L > taxOnCutOffInc + AMT_extraInc) {
          SC_50L = Math.max(0, AMT_tempSurcharge_50L - MR_Deemed);
        } else {
          SC_50L = AMT_tempSurcharge_50L;
        }
        // fmt.Println("\n SC_50L  :",SC_50L)
        if (this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') > 50000000) {
          SC_Deemed = SC_5CR;
        } else if (this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') > 20000000) {
          SC_Deemed = SC_2CR;
        } else if (this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') > 10000000) {
          SC_Deemed = SC_1CR;
        } else {
          SC_Deemed = SC_50L;
        }
        return Math.max(0, itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(SC_Deemed, 0));
      },
"PartB_TTI.TaxPaid.BalTaxPayable": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.AggregateTaxInterestLiability') - this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TotalTaxesPaid'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, -1);
      },
"PartB_TTI.TaxPaid.TaxesPaid.AdvanceTax": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleIT.TaxPayment');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (arr.DateDep >= "2025-04-01" && arr.DateDep <= "2026-03-31") {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                sum += arr.Amt;
              }
            }
          }
        }
        return sum;
      },
"PartB_TTI.TaxPaid.TaxesPaid.SelfAssessmentTax": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleIT.TaxPayment');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (arr.DateDep > "2026-03-31") {
              if (this.jsonService.checkProperty(arr, "Amt")) {
                sum += arr.Amt;
              }
            }
          }
        }
        return sum;
      },
"PartB_TTI.TaxPaid.TaxesPaid.TCS": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleTCS.TotalSchTCS');
        return sum;
      },
"PartB_TTI.TaxPaid.TaxesPaid.TDS": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleTDS1.TotalTDSonSalaries') + this.jsonService.getData('ScheduleTDS2.TotalTDSonOthThanSals') + this.jsonService.getData('ScheduleTDS3.TotalTDS3OnOthThanSal');
        return sum;
      },
"PartB_TTI.TaxPaid.TaxesPaid.TotalTaxesPaid": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.AdvanceTax') + this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TDS') + this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.TCS') + this.jsonService.getData('PartB_TTI.TaxPaid.TaxesPaid.SelfAssessmentTax');
        return sum;
      },
"PartB_TTI.TaxPayDeemedTotIncUs115JC": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleAMT.TaxPayableUnderSec115JC'));
        return sum;
      },
"PartB_TTI.TotalTaxPayablDeemedTotInc": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('PartB_TTI.TaxPayDeemedTotIncUs115JC') + this.jsonService.getData('PartB_TTI.Surcharge') + this.jsonService.getData('PartB_TTI.HealthEduCess');
        return sum;
      },
"Schedule112A.AcquisitionCost112A": elem => {
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr115AD = tempElem1;
            if (arr115AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y" || count > 0) {
          sum = 0.0;
          return sum;
        } else {
          var tempArr2 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "AcquisitionCost")) {
                sum += tempElem2.AcquisitionCost;
              }
            }
          }
          return sum;
        }
      },
"Schedule112A.Balance112A": elem => {
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr115AD = tempElem1;
            if (arr115AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y" || count > 0) {
          sum = 0.0;
          return sum;
        } else {
          var tempArr2 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "Balance")) {
                sum += tempElem2.Balance;
              }
            }
          }
          return sum;
        }
      },
"Schedule112A.CostAcqWithoutIndx112A": elem => {
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr115AD = tempElem1;
            if (arr115AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y" || count > 0) {
          sum = 0.0;
          return sum;
        } else {
          var tempArr2 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "CostAcqWithoutIndx")) {
                sum += tempElem2.CostAcqWithoutIndx;
              }
            }
          }
          return sum;
        }
      },
"Schedule112A.Deductions112A": elem => {
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr115AD = tempElem1;
            if (arr115AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y" || count > 0) {
          sum = 0.0;
          return sum;
        } else {
          var tempArr2 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "TotalDeductions")) {
                sum += tempElem2.TotalDeductions;
              }
            }
          }
          return sum;
        }
      },
"Schedule112A.ExpExclCnctTransfer112A": elem => {
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr115AD = tempElem1;
            if (arr115AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y" || count > 0) {
          sum = 0.0;
          return sum;
        } else {
          var tempArr2 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "ExpExclCnctTransfer")) {
                sum += tempElem2.ExpExclCnctTransfer;
              }
            }
          }
          return sum;
        }
      },
"Schedule112A.FairMktValueCapAst112A": elem => {
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr115AD = tempElem1;
            if (arr115AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y" || count > 0) {
          sum = 0.0;
          return sum;
        } else {
          var tempArr2 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "TotFairMktValueCapAst")) {
                sum += tempElem2.TotFairMktValueCapAst;
              }
            }
          }
          return sum;
        }
      },
"Schedule112A.LTCGBeforelowerB1B2112A": elem => {
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr115AD = tempElem1;
            if (arr115AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y" || count > 0) {
          sum = 0.0;
          return sum;
        } else {
          var tempArr2 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "LTCGBeforelowerB1B2")) {
                sum += tempElem2.LTCGBeforelowerB1B2;
              }
            }
          }
          return sum;
        }
      },
"Schedule112A.SaleValue112A": elem => {
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr115AD = tempElem1;
            if (arr115AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y" || count > 0) {
          sum = 0.0;
          return sum;
        } else {
          var tempArr2 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "TotSaleValue")) {
                sum += tempElem2.TotSaleValue;
              }
            }
          }
          return sum;
        }
      },
"Schedule112A.Schedule112ADtls.Balance": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.TotSaleValue') - this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.TotalDeductions');
        return sum;
      },
"Schedule112A.Schedule112ADtls.CostAcqWithoutIndx": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var max = Math.max(this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.AcquisitionCost'), this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.LTCGBeforelowerB1B2'));
        return max;
      },
"Schedule112A.Schedule112ADtls.FairMktValuePerShareunit": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "AE") {
          return 0.0;
        }
      },
"Schedule112A.Schedule112ADtls.ISINCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "AE") {
          return "INNOTREQUIRD";
        } else if (this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "") {
          return "";
        } else if (this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "BE") {
          if (elem.value == "INNOTREQUIRD") {
            return "";
          }
        }
      },
"Schedule112A.Schedule112ADtls.LTCGBeforelowerB1B2": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var min = Math.min(this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.TotSaleValue'), this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.TotFairMktValueCapAst'));
        return min;
      },
"Schedule112A.Schedule112ADtls.NumSharesUnits": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "AE") {
          return 0;
        }
      },
"Schedule112A.Schedule112ADtls.SalePricePerShareUnit": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "AE") {
          return 0;
        }
      },
"Schedule112A.Schedule112ADtls.ShareUnitName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "AE") {
          return "CONSOLIDATED";
        } else if (this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "") {
          return "";
        } else if (this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "BE") {
          return this.jsonService.getSpecialEnumValue("isin", this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ISINCode'));
        }
      },
"Schedule112A.Schedule112ADtls.TotFairMktValueCapAst": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.NumSharesUnits') * this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.FairMktValuePerShareunit');
        return sum;
      },
"Schedule112A.Schedule112ADtls.TotSaleValue": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var col4 = this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.NumSharesUnits');
        var col5 = this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.SalePricePerShareUnit');
        if (this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "BE") {
          return col4 * col5;
        }
      },
"Schedule112A.Schedule112ADtls.TotalDeductions": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.CostAcqWithoutIndx') + this.jsonService.getData('Schedule112A.Schedule112ADtls.' + selfIndex.toString() + '.ExpExclCnctTransfer');
        return sum;
      },
"Schedule112A.TotalBalance112A": elem => {
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr115AD = tempElem1;
            if (arr115AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y" || count > 0) {
          sum = 0.0;
          return sum;
        } else {
          sum = this.jsonService.getData('Schedule112A.Balance112A');
          return sum;
        }
      },
"Schedule115AD.AcquisitionCost115AD": elem => {
        var flag = false;
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr112AD = tempElem1;
            if (arr112AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y") {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
            if (count == 0) {
              flag = true;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y" && count == 0) {
          flag = true;
        }
        var sum = 0.0;
        if (flag) {
          var tempArr2 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "AcquisitionCost")) {
                sum += tempElem2.AcquisitionCost;
              }
            }
          }
          return sum;
        } else {
          sum = 0.0;
        }
        return sum;
      },
"Schedule115AD.Balance115AD": elem => {
        var flag = false;
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr112AD = tempElem1;
            if (arr112AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y") {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
            if (count == 0) {
              flag = true;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y" && count == 0) {
          flag = true;
        }
        var sum = 0.0;
        if (flag) {
          var tempArr2 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "Balance")) {
                sum += tempElem2.Balance;
              }
            }
          }
          return sum;
        } else {
          sum = 0.0;
        }
        return sum;
      },
"Schedule115AD.CostAcqWithoutIndx115AD": elem => {
        var flag = false;
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr112AD = tempElem1;
            if (arr112AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y") {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
            if (count == 0) {
              flag = true;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y" && count == 0) {
          flag = true;
        }
        var sum = 0.0;
        if (flag) {
          var tempArr2 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "CostAcqWithoutIndx")) {
                sum += tempElem2.CostAcqWithoutIndx;
              }
            }
          }
          return sum;
        } else {
          sum = 0.0;
        }
        return sum = 0.0;
      },
"Schedule115AD.Deductions115AD": elem => {
        var flag = false;
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr112AD = tempElem1;
            if (arr112AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y") {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
            if (count == 0) {
              flag = true;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y" && count == 0) {
          flag = true;
        }
        var sum = 0.0;
        if (flag) {
          var tempArr2 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "TotalDeductions")) {
                sum += tempElem2.TotalDeductions;
              }
            }
          }
          return sum;
        } else {
          sum = 0.0;
        }
        return sum;
      },
"Schedule115AD.ExpExclCnctTransfer115AD": elem => {
        var flag = false;
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr112AD = tempElem1;
            if (arr112AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y") {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
            if (count == 0) {
              flag = true;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y" && count == 0) {
          flag = true;
        }
        var sum = 0.0;
        if (flag) {
          var tempArr2 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "ExpExclCnctTransfer")) {
                sum += tempElem2.ExpExclCnctTransfer;
              }
            }
          }
          return sum;
        } else {
          sum = 0.0;
        }
        return sum;
      },
"Schedule115AD.FairMktValueCapAst115AD": elem => {
        var flag = false;
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr112AD = tempElem1;
            if (arr112AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y") {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
            if (count == 0) {
              flag = true;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y" && count == 0) {
          flag = true;
        }
        var sum = 0.0;
        if (flag) {
          var tempArr2 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "TotFairMktValueCapAst")) {
                sum += tempElem2.TotFairMktValueCapAst;
              }
            }
          }
          return sum;
        } else {
          sum = 0.0;
        }
        return sum;
      },
"Schedule115AD.LTCGBeforelowerB1B2115AD": elem => {
        var flag = false;
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr112AD = tempElem1;
            if (arr112AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y") {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
            if (count == 0) {
              flag = true;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y" && count == 0) {
          flag = true;
        }
        var sum = 0.0;
        if (flag) {
          var tempArr2 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "LTCGBeforelowerB1B2")) {
                sum += tempElem2.LTCGBeforelowerB1B2;
              }
            }
          }
          return sum;
        } else {
          sum = 0.0;
        }
        return sum;
      },
"Schedule115AD.SaleValue115AD": elem => {
        var flag = false;
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr112AD = tempElem1;
            if (arr112AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y") {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
            if (count == 0) {
              flag = true;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y" && count == 0) {
          flag = true;
        }
        var sum = 0.0;
        if (flag) {
          var tempArr2 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              if (this.jsonService.checkProperty(tempElem2, "TotSaleValue")) {
                sum += tempElem2.TotSaleValue;
              }
            }
          }
          return sum;
        } else {
          sum = 0.0;
        }
        return sum;
      },
"Schedule115AD.Schedule115ADDtls.Balance": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.TotSaleValue') - this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.TotalDeductions');
        return Math.round(sum);
      },
"Schedule115AD.Schedule115ADDtls.CostAcqWithoutIndx": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return Math.max(this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.AcquisitionCost'), this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.LTCGBeforelowerB1B2'));
      },
"Schedule115AD.Schedule115ADDtls.FairMktValuePerShareunit": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "AE") {
          return 0.0;
        }
      },
"Schedule115AD.Schedule115ADDtls.ISINCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "AE") {
          return "INNOTREQUIRD";
        } else if (this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "") {
          return "";
        } else if (this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "BE") {
          if (elem.value == "INNOTREQUIRD") {
            return "";
          }
        }
      },
"Schedule115AD.Schedule115ADDtls.LTCGBeforelowerB1B2": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return Math.min(this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.TotSaleValue'), this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.TotFairMktValueCapAst'));
      },
"Schedule115AD.Schedule115ADDtls.NumSharesUnits": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "AE") {
          return 0;
        }
      },
"Schedule115AD.Schedule115ADDtls.SalePricePerShareUnit": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "AE") {
          return 0;
        }
      },
"Schedule115AD.Schedule115ADDtls.ShareUnitName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "AE") {
          return "CONSOLIDATED";
        } else if (this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "") {
          return "";
        } else if (this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "BE") {
          return this.jsonService.getSpecialEnumValue("isin", this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ISINCode'));
        }
      },
"Schedule115AD.Schedule115ADDtls.TotFairMktValueCapAst": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.NumSharesUnits') * this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.FairMktValuePerShareunit');
      },
"Schedule115AD.Schedule115ADDtls.TotSaleValue": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var col4 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.NumSharesUnits');
        var col5 = this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.SalePricePerShareUnit');
        if (this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ShareOnOrBefore') == "BE") {
          return col4 * col5;
        }
      },
"Schedule115AD.Schedule115ADDtls.TotalDeductions": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.CostAcqWithoutIndx') + this.jsonService.getData('Schedule115AD.Schedule115ADDtls.' + selfIndex.toString() + '.ExpExclCnctTransfer');
      },
"Schedule115AD.TotalBalance115AD": elem => {
        var flag = false;
        var count = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule112A.Schedule112ADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr112AD = tempElem1;
            if (arr112AD.ShareOnOrBefore != "") {
              count++;
              break;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.FiiFpiFlag') == "Y") {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
            if (count == 0) {
              flag = true;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y" && count == 0) {
          flag = true;
        }
        var sum = 0.0;
        if (flag) {
          var sum = 0.0;
          sum = this.jsonService.getData('Schedule115AD.Balance115AD');
          return sum;
        } else {
          sum = 0.0;
        }
        return sum;
      },
"Schedule5A2014.TotalHeadIncome.AmtApprndOfSpouse": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule5A2014.HPHeadIncome.AmtApprndOfSpouse') + this.jsonService.getData('Schedule5A2014.CapGainHeadIncome.AmtApprndOfSpouse') + this.jsonService.getData('Schedule5A2014.OtherSourcesHeadIncome.AmtApprndOfSpouse');
        return sum;
      },
"Schedule5A2014.TotalHeadIncome.AmtTDSDeducted": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule5A2014.HPHeadIncome.AmtTDSDeducted') + this.jsonService.getData('Schedule5A2014.CapGainHeadIncome.AmtTDSDeducted') + this.jsonService.getData('Schedule5A2014.OtherSourcesHeadIncome.AmtTDSDeducted');
        return sum;
      },
"Schedule5A2014.TotalHeadIncome.IncRecvdUndHead": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule5A2014.HPHeadIncome.IncRecvdUndHead') + this.jsonService.getData('Schedule5A2014.CapGainHeadIncome.IncRecvdUndHead') + this.jsonService.getData('Schedule5A2014.OtherSourcesHeadIncome.IncRecvdUndHead');
        return sum;
      },
"Schedule5A2014.TotalHeadIncome.TDSApprndOfSpouse": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule5A2014.HPHeadIncome.TDSApprndOfSpouse') + this.jsonService.getData('Schedule5A2014.CapGainHeadIncome.TDSApprndOfSpouse') + this.jsonService.getData('Schedule5A2014.OtherSourcesHeadIncome.TDSApprndOfSpouse');
        return sum;
      },
"Schedule80C.TotalAmt": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80C.Schedule80CDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "Amount")) {
              sum += arr.Amount;
            }
          }
        }
        return sum;
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.EligibleAmountOfDedn": elem => {
        var sum = 0.0;
        sum = Math.min(100000, this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SelfAndFamily') + this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SelfAndFamilySeniorCitizen') + this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.Parents') + this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizen'));
        return Math.min(this.jsonService.getData('PartB_TI.GrossTotalIncome'), sum);
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.HealthInsPremSlfFam": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "Y" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamHIDtls.Sch80DInsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "HealthInsAmt")) {
              sum += tempElem1.HealthInsAmt;
            }
          }
        }
        return sum;
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremParents": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") {
          return sum;
        } else {
          if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "Y" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
            return sum;
          }
          var tempArr1 = this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsHIDtls.Sch80DInsDtls');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              if (this.jsonService.checkProperty(tempElem1, "HealthInsAmt")) {
                sum += tempElem1.HealthInsAmt;
              }
            }
          }
          return sum;
        }
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremParentsSrCtzn": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") {
          return sum;
        } else {
          if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "N" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
            return sum;
          }
          var tempArr1 = this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsSrCtznHIDtls.Sch80DInsDtls');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              if (this.jsonService.checkProperty(tempElem1, "HealthInsAmt")) {
                sum += tempElem1.HealthInsAmt;
              }
            }
          }
          return sum;
        }
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremSlfFamSrCtzn": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "N" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamSrCtznHIDtls.Sch80DInsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "HealthInsAmt")) {
              sum += tempElem1.HealthInsAmt;
            }
          }
        }
        return sum;
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.MedicalExpParentsSrCtzn": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") {
          return 0.0;
        } else {
          if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "N" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
            return 0.0;
          }
        }
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.MedicalExpSlfFamSrCtzn": elem => {
        if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "N" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return 0.0;
        }
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.Parents": elem => {
        var sum = 0.0;
        sum = Math.min(25000, this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremParents') + this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpParents'));
        return sum;
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizen": elem => {
        var sum = 0.0;
        sum = Math.min(50000, this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremParentsSrCtzn') + this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpParentsSrCtzn') + this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.MedicalExpParentsSrCtzn'));
        return sum;
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag": elem => {
        var val = "";
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") {
          return val;
        }
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpParents": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") {
          return 0.0;
        } else {
          if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "Y" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
            return 0.0;
          }
        }
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpParentsSrCtzn": elem => {
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") {
          return 0.0;
        } else {
          if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "N" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
            return 0.0;
          }
        }
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpSlfFam": elem => {
        if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "Y" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return 0.0;
        }
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpSlfFamSrCtzn": elem => {
        if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "N" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return 0.0;
        }
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsHIDtls.TotalPayments": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "Y" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsHIDtls.Sch80DInsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "HealthInsAmt")) {
              sum += arr.HealthInsAmt;
            }
          }
        }
        return Math.max(0, Math.round(sum));
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsSrCtznHIDtls.TotalPayments": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "N" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsSrCtznHIDtls.Sch80DInsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "HealthInsAmt")) {
              sum += arr.HealthInsAmt;
            }
          }
        }
        return Math.max(0, Math.round(sum));
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamHIDtls.TotalPayments": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "Y" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamHIDtls.Sch80DInsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "HealthInsAmt")) {
              sum += arr.HealthInsAmt;
            }
          }
        }
        return Math.max(0, Math.round(sum));
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamSrCtznHIDtls.TotalPayments": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "N" || this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamSrCtznHIDtls.Sch80DInsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "HealthInsAmt")) {
              sum += arr.HealthInsAmt;
            }
          }
        }
        return Math.max(0, Math.round(sum));
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.SelfAndFamily": elem => {
        var sum = 0.0;
        sum = Math.min(25000, this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpSlfFam') + this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.HealthInsPremSlfFam'));
        return sum;
      },
"Schedule80D.Sec80DSelfFamSrCtznHealth.SelfAndFamilySeniorCitizen": elem => {
        var sum = 0.0;
        sum = Math.min(50000, this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremSlfFamSrCtzn') + this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpSlfFamSrCtzn') + this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.MedicalExpSlfFamSrCtzn'));
        return sum;
      },
"Schedule80DD.DeductionAmount": elem => {
        var sum = 0.0;
        if ((this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" || this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") && this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
          return sum;
        } else {
          if (this.jsonService.getData('Schedule80DD.NatureOfDisability') == "1") {
            return Math.min(75000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          } else if (this.jsonService.getData('Schedule80DD.NatureOfDisability') == "2") {
            return Math.min(125000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          } else {
            return sum;
          }
        }
      },
"Schedule80DD.Form10IAAckNum": elem => {
        if (this.jsonService.getData('Schedule80DD.TypeOfDisability') == "2") {
          return "";
        }
      },
"Schedule80DD.Form10IAFilingDate": elem => {
        if (this.jsonService.getData('Schedule80DD.TypeOfDisability') == "2") {
          return "";
        }
      },
"Schedule80E.TotalInterest80E": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80E.Schedule80EDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Interest80E")) {
              sum += tempElem1.Interest80E;
            }
          }
        }
        return sum;
      },
"Schedule80EE.TotalInterest80EE": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80EE.Schedule80EEDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Interest80EE")) {
              sum += tempElem1.Interest80EE;
            }
          }
        }
        return sum;
      },
"Schedule80EEA.TotalInterest80EEA": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80EEA.Schedule80EEADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "Interest80EEA")) {
              sum += arr.Interest80EEA;
            }
          }
        }
        return sum;
      },
"Schedule80EEB.TotalInterest80EEB": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80EEB.Schedule80EEBDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "Interest80EEB")) {
              sum += arr.Interest80EEB;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don100Percent.DoneeWithPan.AddressDetail.StateCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan.' + selfIndex.toString() + '.AddressDetail.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan.' + selfIndex.toString() + '.AddressDetail.PinCode'));
        }
      },
"Schedule80G.Don100Percent.DoneeWithPan.DonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash') + this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode');
        return sum;
      },
"Schedule80G.Don100Percent.DoneeWithPan.EligibleDonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash') > 2000) {
          sum += 0.0;
        } else {
          sum += this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash');
        }
        sum += this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode');
        sum = Math.min(sum, this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112'));
        return Math.max(0, sum);
      },
"Schedule80G.Don100Percent.DoneeWithPan.IFSCCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode') > 0) {} else {
          return "";
        }
      },
"Schedule80G.Don100Percent.DoneeWithPan.TransactionRefNum": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode') > 0) {} else {
          return "";
        }
      },
"Schedule80G.Don100Percent.TotDon100Percent": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmt")) {
              sum += tempElem1.DonationAmt;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don100Percent.TotDon100PercentCash": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtCash")) {
              sum += tempElem1.DonationAmtCash;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don100Percent.TotDon100PercentOtherMode": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtOtherMode")) {
              sum += tempElem1.DonationAmtOtherMode;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don100Percent.TotEligibleDon100Percent": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don100Percent.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "EligibleDonationAmt")) {
              sum += tempElem1.EligibleDonationAmt;
            }
          }
        }
        sum = Math.min(sum, this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112'));
        return Math.max(0, sum);
      },
"Schedule80G.Don100PercentApprReqd.DoneeWithPan.AddressDetail.StateCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.AddressDetail.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.AddressDetail.PinCode'));
        }
      },
"Schedule80G.Don100PercentApprReqd.DoneeWithPan.DonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash') + this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode');
        return sum;
      },
"Schedule80G.Don100PercentApprReqd.DoneeWithPan.EligibleDonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash') > 2000) {
          sum += 0.0;
        } else {
          sum += this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash');
        }
        sum += this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode');
        sum = Math.min(sum, this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112'));
        return Math.max(0, sum);
      },
"Schedule80G.Don100PercentApprReqd.DoneeWithPan.IFSCCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode') > 0) {} else {
          return "";
        }
      },
"Schedule80G.Don100PercentApprReqd.DoneeWithPan.TransactionRefNum": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode') > 0) {} else {
          return "";
        }
      },
"Schedule80G.Don100PercentApprReqd.TotDon100PercentApprReqd": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmt")) {
              sum += tempElem1.DonationAmt;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don100PercentApprReqd.TotDon100PercentApprReqdCash": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtCash")) {
              sum += tempElem1.DonationAmtCash;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don100PercentApprReqd.TotDon100PercentApprReqdOtherMode": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtOtherMode")) {
              sum += tempElem1.DonationAmtOtherMode;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don100PercentApprReqd.TotEligibleDon100PercentApprReqd": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don100PercentApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "EligibleDonationAmt")) {
              sum += tempElem1.EligibleDonationAmt;
            }
          }
        }
        var Calc_Section80GG = 0.0;
        Calc_Section80GG = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80GG'), 60000, this.jsonService.getData('PartB_TI.GrossTotalIncome'));
        var adj = 0.1 * (this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112') - (this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80C') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCC') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCDEmployeeOrSE') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCD1B') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCDEmployer') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80D') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80DD') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80DDB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80E') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EE') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EEA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EEB') + Calc_Section80GG + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80GGA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80GGC') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80QQB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80RRB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80TTA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80TTB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80U') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.AnyOthSec80CCH')));
        sum = Math.min(sum, adj);
        return Math.max(0, sum);
      },
"Schedule80G.Don50PercentApprReqd.DoneeWithPan.AddressDetail.StateCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.AddressDetail.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.AddressDetail.PinCode'));
        }
      },
"Schedule80G.Don50PercentApprReqd.DoneeWithPan.DonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash') + this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode');
        return sum;
      },
"Schedule80G.Don50PercentApprReqd.DoneeWithPan.EligibleDonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash') > 2000) {
          sum += 0.0;
        } else {
          sum += this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash');
        }
        sum += this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode');
        sum = Math.min(itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum / 2, 0), this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112'));
        return Math.max(0, sum);
      },
"Schedule80G.Don50PercentApprReqd.DoneeWithPan.IFSCCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode') > 0) {} else {
          return "";
        }
      },
"Schedule80G.Don50PercentApprReqd.DoneeWithPan.TransactionRefNum": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode') > 0) {} else {
          return "";
        }
      },
"Schedule80G.Don50PercentApprReqd.TotDon50PercentApprReqd": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmt")) {
              sum += tempElem1.DonationAmt;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don50PercentApprReqd.TotDon50PercentApprReqdCash": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtCash")) {
              sum += tempElem1.DonationAmtCash;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don50PercentApprReqd.TotDon50PercentApprReqdOtherMode": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtOtherMode")) {
              sum += tempElem1.DonationAmtOtherMode;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don50PercentApprReqd.TotEligibleDon50PercentApprReqd": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don50PercentApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "EligibleDonationAmt")) {
              sum += tempElem1.EligibleDonationAmt;
            }
          }
        }
        var Calc_Section80GG = 0.0;
        Calc_Section80GG = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80GG'), 60000, this.jsonService.getData('PartB_TI.GrossTotalIncome'));
        var adj = 0.1 * (this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112') - (this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80C') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCC') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCDEmployeeOrSE') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCD1B') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCDEmployer') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80D') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80DD') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80DDB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80E') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EE') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EEA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EEB') + Calc_Section80GG + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80GGA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80GGC') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80QQB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80RRB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80TTA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80TTB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80U') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.AnyOthSec80CCH')));
        adj = Math.max(0, 0.5 * (adj - this.jsonService.getData('Schedule80G.Don100PercentApprReqd.TotEligibleDon100PercentApprReqd')));
        sum = Math.min(sum, adj);
        return Math.max(0, sum);
      },
"Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.AddressDetail.StateCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.' + selfIndex.toString() + '.AddressDetail.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.' + selfIndex.toString() + '.AddressDetail.PinCode'));
        }
      },
"Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.DonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash') + this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode');
        return sum;
      },
"Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.EligibleDonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash') > 2000) {
          sum += 0.0;
        } else {
          sum += this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtCash');
        }
        sum += this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode');
        sum = Math.min(itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum / 2, 0), this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112'));
        return Math.max(0, sum);
      },
"Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.IFSCCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode') > 0) {} else {
          return "";
        }
      },
"Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.TransactionRefNum": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan.' + selfIndex.toString() + '.DonationAmtOtherMode') > 0) {} else {
          return "";
        }
      },
"Schedule80G.Don50PercentNoApprReqd.TotDon50PercentNoApprReqd": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmt")) {
              sum += tempElem1.DonationAmt;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don50PercentNoApprReqd.TotDon50PercentNoApprReqdCash": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtCash")) {
              sum += tempElem1.DonationAmtCash;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don50PercentNoApprReqd.TotDon50PercentNoApprReqdOtherMode": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtOtherMode")) {
              sum += tempElem1.DonationAmtOtherMode;
            }
          }
        }
        return sum;
      },
"Schedule80G.Don50PercentNoApprReqd.TotEligibleDon50Percent": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "EligibleDonationAmt")) {
              sum += tempElem1.EligibleDonationAmt;
            }
          }
        }
        sum = Math.min(sum, this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112'));
        return Math.max(0, sum);
      },
"Schedule80G.TotalDonationsUs80G": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('Schedule80G.Don100Percent.TotDon100Percent');
        sum += this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.TotDon50PercentNoApprReqd');
        sum += this.jsonService.getData('Schedule80G.Don100PercentApprReqd.TotDon100PercentApprReqd');
        sum += this.jsonService.getData('Schedule80G.Don50PercentApprReqd.TotDon50PercentApprReqd');
        return sum;
      },
"Schedule80G.TotalDonationsUs80GCash": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('Schedule80G.Don100Percent.TotDon100PercentCash');
        sum += this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.TotDon50PercentNoApprReqdCash');
        sum += this.jsonService.getData('Schedule80G.Don100PercentApprReqd.TotDon100PercentApprReqdCash');
        sum += this.jsonService.getData('Schedule80G.Don50PercentApprReqd.TotDon50PercentApprReqdCash');
        return sum;
      },
"Schedule80G.TotalDonationsUs80GOtherMode": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('Schedule80G.Don100Percent.TotDon100PercentOtherMode');
        sum += this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.TotDon50PercentNoApprReqdOtherMode');
        sum += this.jsonService.getData('Schedule80G.Don100PercentApprReqd.TotDon100PercentApprReqdOtherMode');
        sum += this.jsonService.getData('Schedule80G.Don50PercentApprReqd.TotDon50PercentApprReqdOtherMode');
        return sum;
      },
"Schedule80G.TotalEligibleDonationsUs80G": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('Schedule80G.Don100Percent.TotEligibleDon100Percent');
        sum += this.jsonService.getData('Schedule80G.Don50PercentNoApprReqd.TotEligibleDon50Percent');
        sum += this.jsonService.getData('Schedule80G.Don100PercentApprReqd.TotEligibleDon100PercentApprReqd');
        sum += this.jsonService.getData('Schedule80G.Don50PercentApprReqd.TotEligibleDon50PercentApprReqd');
        return sum;
      },
"Schedule80GGA.DonationDtlsSciRsrchRuralDev.AddressDetail.StateCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('Schedule80GGA.DonationDtlsSciRsrchRuralDev.' + selfIndex.toString() + '.AddressDetail.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('Schedule80GGA.DonationDtlsSciRsrchRuralDev.' + selfIndex.toString() + '.AddressDetail.PinCode'));
        }
      },
"Schedule80GGA.DonationDtlsSciRsrchRuralDev.DonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule80GGA.DonationDtlsSciRsrchRuralDev.' + selfIndex.toString() + '.DonationAmtCash') + this.jsonService.getData('Schedule80GGA.DonationDtlsSciRsrchRuralDev.' + selfIndex.toString() + '.DonationAmtOtherMode');
        return sum;
      },
"Schedule80GGA.DonationDtlsSciRsrchRuralDev.EligibleDonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80GGA.DonationDtlsSciRsrchRuralDev.' + selfIndex.toString() + '.DonationAmtCash') > 2000) {
          sum += 0.0;
        } else {
          sum += this.jsonService.getData('Schedule80GGA.DonationDtlsSciRsrchRuralDev.' + selfIndex.toString() + '.DonationAmtCash');
        }
        sum += this.jsonService.getData('Schedule80GGA.DonationDtlsSciRsrchRuralDev.' + selfIndex.toString() + '.DonationAmtOtherMode');
        sum = Math.min(sum, this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112'));
        if (sum < 0) {
          sum = 0.0;
        }
        return sum;
      },
"Schedule80GGA.TotalDonationAmtCash80GGA": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80GGA.DonationDtlsSciRsrchRuralDev');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtCash")) {
              sum += tempElem1.DonationAmtCash;
            }
          }
        }
        return sum;
      },
"Schedule80GGA.TotalDonationAmtOtherMode80GGA": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80GGA.DonationDtlsSciRsrchRuralDev');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtOtherMode")) {
              sum += tempElem1.DonationAmtOtherMode;
            }
          }
        }
        return sum;
      },
"Schedule80GGA.TotalDonationsUs80GGA": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80GGA.DonationDtlsSciRsrchRuralDev');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmt")) {
              sum += tempElem1.DonationAmt;
            }
          }
        }
        return sum;
      },
"Schedule80GGA.TotalEligibleDonationAmt80GGA": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80GGA.DonationDtlsSciRsrchRuralDev');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "EligibleDonationAmt")) {
              sum += tempElem1.EligibleDonationAmt;
            }
          }
        }
        return sum;
      },
"Schedule80GGC.Schedule80GGCDetails.DonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum += this.jsonService.getData('Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.DonationAmtCash') + this.jsonService.getData('Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.DonationAmtOtherMode');
        return sum;
      },
"Schedule80GGC.Schedule80GGCDetails.EligibleDonationAmt": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.DonationAmtCash') > 0) {
          sum += 0.0;
        }
        sum += this.jsonService.getData('Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.DonationAmtOtherMode');
        sum = Math.min(sum, this.jsonService.getData('PartB_TI.GrossTotalIncome'));
        if (sum < 0) {
          sum = 0.0;
        }
        return sum;
      },
"Schedule80GGC.Schedule80GGCDetails.IFSCCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var val = "";
        if (this.jsonService.getData('Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.DonationAmtCash') > 0) {
          return val;
        }
      },
"Schedule80GGC.Schedule80GGCDetails.TransactionRefNum": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var val = "";
        if (this.jsonService.getData('Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.DonationAmtCash') > 0) {
          return val;
        }
      },
"Schedule80GGC.TotalDonationAmtCash80GGC": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80GGC.Schedule80GGCDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtCash")) {
              sum += tempElem1.DonationAmtCash;
            }
          }
        }
        return sum;
      },
"Schedule80GGC.TotalDonationAmtOtherMode80GGC": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80GGC.Schedule80GGCDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmtOtherMode")) {
              sum += tempElem1.DonationAmtOtherMode;
            }
          }
        }
        return sum;
      },
"Schedule80GGC.TotalDonationsUs80GGC": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80GGC.Schedule80GGCDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "DonationAmt")) {
              sum += tempElem1.DonationAmt;
            }
          }
        }
        return sum;
      },
"Schedule80GGC.TotalEligibleDonationAmt80GGC": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Schedule80GGC.Schedule80GGCDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "EligibleDonationAmt")) {
              sum += arr.EligibleDonationAmt;
            }
          }
        }
        sum = Math.min(sum, this.jsonService.getData('PartB_TI.GrossTotalIncome'));
        return Math.max(sum, 0.0);
      },
"Schedule80U.DeductionAmount": elem => {
        var sum = 0.0;
        if ((this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" || this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") && this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
          return sum;
        } else {
          if (this.jsonService.getData('Schedule80U.NatureOfDisability') == "1") {
            return Math.min(75000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          } else if (this.jsonService.getData('Schedule80U.NatureOfDisability') == "2") {
            return Math.min(125000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          } else {
            var val = 0.0;
            return val;
          }
        }
      },
"Schedule80U.Form10IAAckNum": elem => {
        if (this.jsonService.getData('Schedule80U.TypeOfDisability') == "2") {
          return "";
        }
      },
"Schedule80U.Form10IAFilingDate": elem => {
        if (this.jsonService.getData('Schedule80U.TypeOfDisability') == "2") {
          return "";
        }
      },
"Schedule80U.TypeOfDisability": elem => {
        var dis = "";
        if ((this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" || this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") && this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
          return dis;
        }
      },
"ScheduleAL.ImmovableDetails.AddressAL.StateCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleAL.ImmovableDetails.' + selfIndex.toString() + '.AddressAL.CountryCode') != "" && this.jsonService.getData('ScheduleAL.ImmovableDetails.' + selfIndex.toString() + '.AddressAL.CountryCode') != "91") {
          return "99";
        } else if (this.jsonService.getData('ScheduleAL.ImmovableDetails.' + selfIndex.toString() + '.AddressAL.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('ScheduleAL.ImmovableDetails.' + selfIndex.toString() + '.AddressAL.PinCode'));
        }
      },
"ScheduleAL.ImmovableDetails.AddressAL.ZipCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleAL.ImmovableDetails.' + selfIndex.toString() + '.AddressAL.CountryCode') == "91") {
          return "";
        }
      },
"ScheduleAMT.AdjustedUnderSec115JC": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          sum = this.jsonService.getData('ScheduleAMT.TotalIncItemPartBTI') + this.jsonService.getData('ScheduleAMT.DeductionClaimUndrAnySec');
        } else {
          sum = 0.0;
        }
        return sum;
      },
"ScheduleAMT.DeductionClaimUndrAnySec": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          sum = Math.min(this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.TotalChapVIADeductions') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80QQB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80RRB'), this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80QQB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80RRB'));
        } else {
          sum = 0.0;
        }
        return sum;
      },
"ScheduleAMT.TaxPayableUnderSec115JC": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          if (this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC') > 2000000 && this.jsonService.getData('ScheduleAMT.DeductionClaimUndrAnySec') > 0) {
            sum = 0.185 * this.jsonService.getData('ScheduleAMT.AdjustedUnderSec115JC');
          }
        } else {
          sum = 0.0;
        }
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"ScheduleAMT.TotalIncItemPartBTI": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          sum = this.jsonService.getData('PartB_TI.TotalIncome');
        } else {
          sum = 0.0;
        }
        return sum;
      },
"ScheduleAMTC.AmtLiabilityAvailable": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleAMTC.TotBalAMTCreditCF');
        return sum;
      },
"ScheduleAMTC.AmtTaxCreditAvailable": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleAMTC.TaxOthProvisions') - this.jsonService.getData('ScheduleAMTC.TaxSection115JC'));
        return sum;
      },
"ScheduleAMTC.CurrAssYr": elem => {
        return "2026-27";
      },
"ScheduleAMTC.CurrYrAmtCreditFwd": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleAMTC.TaxSection115JC') - this.jsonService.getData('ScheduleAMTC.TaxOthProvisions') - (this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.Section90') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.Section91') - Math.max(0, this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.GrossTaxLiability'))));
        if (this.jsonService.getData('ScheduleAMTC.TaxSection115JC') - this.jsonService.getData('ScheduleAMTC.TaxOthProvisions') < 0 && this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.Section90') + this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.TaxRelief.Section91') - Math.max(0, this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.GrossTaxLiability')) < 0) {
          sum = 0.0;
        }
        return sum;
      },
"ScheduleAMTC.CurrYrCreditCarryFwd": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleAMTC.CurrYrAmtCreditFwd');
        return sum;
      },
"ScheduleAMTC.ScheduleAMTCDtls.AmtCreditBalBroughtFwd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleAMTC.ScheduleAMTCDtls.' + selfIndex.toString() + '.Gross') - this.jsonService.getData('ScheduleAMTC.ScheduleAMTCDtls.' + selfIndex.toString() + '.AmtCreditSetOfEy'));
        return sum;
      },
"ScheduleAMTC.ScheduleAMTCDtls.AmtCreditSetOfEy": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleAMTC.ScheduleAMTCDtls.' + selfIndex.toString() + '.AssYr') == "2025-26") {
          return sum;
        }
      },
"ScheduleAMTC.ScheduleAMTCDtls.AmtCreditUtilized": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          sum = 0.0;
          return sum;
        }
      },
"ScheduleAMTC.ScheduleAMTCDtls.BalAmtCreditCarryFwd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          sum = 0.0;
        } else {
          sum = Math.max(0, this.jsonService.getData('ScheduleAMTC.ScheduleAMTCDtls.' + selfIndex.toString() + '.AmtCreditBalBroughtFwd') - this.jsonService.getData('ScheduleAMTC.ScheduleAMTCDtls.' + selfIndex.toString() + '.AmtCreditUtilized'));
        }
        return sum;
      },
"ScheduleAMTC.TaxOthProvisions": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.GrossTaxLiability');
        return sum;
      },
"ScheduleAMTC.TaxSection115JC": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('PartB_TTI.TotalTaxPayablDeemedTotInc');
        return sum;
      },
"ScheduleAMTC.TaxSection115JD": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleAMTC.TotAmtCreditUtilisedCY');
        return sum;
      },
"ScheduleAMTC.TotAMTGross": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleAMTC.ScheduleAMTCDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Gross")) {
              sum += tempElem1.Gross;
            }
          }
        }
        sum += this.jsonService.getData('ScheduleAMTC.CurrYrCreditCarryFwd');
        return sum;
      },
"ScheduleAMTC.TotAmtCreditUtilisedCY": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleAMTC.ScheduleAMTCDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "AmtCreditUtilized")) {
              sum += tempElem1.AmtCreditUtilized;
            }
          }
        }
        return sum;
      },
"ScheduleAMTC.TotBalAMTCreditCF": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleAMTC.ScheduleAMTCDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "BalAmtCreditCarryFwd")) {
              sum += tempElem1.BalAmtCreditCarryFwd;
            }
          }
        }
        sum += this.jsonService.getData('ScheduleAMTC.CurrYrCreditCarryFwd');
        return sum;
      },
"ScheduleAMTC.TotBalBF": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleAMTC.ScheduleAMTCDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "AmtCreditBalBroughtFwd")) {
              sum += tempElem1.AmtCreditBalBroughtFwd;
            }
          }
        }
        return sum;
      },
"ScheduleAMTC.TotSetOffEys": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleAMTC.ScheduleAMTCDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "AmtCreditSetOfEy")) {
              sum += tempElem1.AmtCreditSetOfEy;
            }
          }
        }
        return sum;
      },
"ScheduleBFLA.HP.IncBFLA.BFlossPrevYrUndSameHeadSetoff": elem => {
        var bflahp = 0.0;
        var bflahpsetoff = 0.0;
        var bflahpinc = 0.0;
        bflahpsetoff = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalHPPTILossCF');
        bflahpinc = this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.IncOfCurYrUndHeadFromCYLA');
        bflahp = Math.min(bflahpinc, bflahpsetoff);
        return bflahp;
      },
"ScheduleBFLA.HP.IncBFLA.IncOfCurYrAfterSetOffBFLosses": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.IncOfCurYrUndHeadFromCYLA') - this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.BFlossPrevYrUndSameHeadSetoff'));
        return sum;
      },
"ScheduleBFLA.HP.IncBFLA.IncOfCurYrUndHeadFromCYLA": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.HP.IncCYLA.IncOfCurYrAfterSetOff');
        return sum;
      },
"ScheduleBFLA.IncOSDTAA.IncBFLA.IncOfCurYrAfterSetOffBFLosses": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleBFLA.IncOSDTAA.IncBFLA.IncOfCurYrUndHeadFromCYLA'));
        return sum;
      },
"ScheduleBFLA.IncOSDTAA.IncBFLA.IncOfCurYrUndHeadFromCYLA": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.IncOfCurYrAfterSetOff');
        return sum;
      },
"ScheduleBFLA.IncomeOfCurrYrAftCYLABFLA": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleBFLA.Salary.IncBFLA.IncOfCurYrAfterSetOffBFLosses') + this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.IncOfCurYrAfterSetOffBFLosses') + this.jsonService.getData('ScheduleBFLA.STCG20Per.IncBFLA.IncOfCurYrAfterSetOffBFLosses') + this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.IncOfCurYrAfterSetOffBFLosses') + this.jsonService.getData('ScheduleBFLA.STCGAppRate.IncBFLA.IncOfCurYrAfterSetOffBFLosses') + this.jsonService.getData('ScheduleBFLA.STCGDTAARate.IncBFLA.IncOfCurYrAfterSetOffBFLosses') + this.jsonService.getData('ScheduleBFLA.LTCG12_5Per.IncBFLA.IncOfCurYrAfterSetOffBFLosses') + this.jsonService.getData('ScheduleBFLA.LTCGDTAARate.IncBFLA.IncOfCurYrAfterSetOffBFLosses') + this.jsonService.getData('ScheduleBFLA.OthSrcExclRaceHorse.IncBFLA.IncOfCurYrAfterSetOffBFLosses') + this.jsonService.getData('ScheduleBFLA.OthSrcRaceHorse.IncBFLA.IncOfCurYrAfterSetOffBFLosses') + this.jsonService.getData('ScheduleBFLA.IncOSDTAA.IncBFLA.IncOfCurYrAfterSetOffBFLosses'));
        return sum;
      },
"ScheduleBFLA.LTCG12_5Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff": elem => {
        if (this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "") {
          var bfsetoff = 0.0;
          var bflaltcgsetoff = 0.0;
          var bflatwelvefivepinc = 0.0;
          bflaltcgsetoff = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalLTCGPTILossCF');
          var bflastcgsetoff = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalSTCGPTILossCF');
          var bflaordersetoff = 0.0;
          var stcgsetoff = 0.0;
          bflaordersetoff = this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCGAppRate.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCG20Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
          stcgsetoff = Math.max(0, bflastcgsetoff - bflaordersetoff);
          var ltcgordersetoff = 0.0;
          var ltcgsetoff = 0.0;
          var setoff = 0.0;
          var ssetoff = 0.0;
          var ltcgIncome = 0.0;
          ltcgsetoff = Math.max(0, bflaltcgsetoff - ltcgordersetoff);
          setoff = Math.min(Math.max(0, ltcgIncome - bflaltcgsetoff), stcgsetoff);
          stcgsetoff = Math.max(0, stcgsetoff - setoff);
          var ltcginc = this.jsonService.getData('ScheduleBFLA.LTCG12_5Per.IncBFLA.IncOfCurYrUndHeadFromCYLA');
          var lsetoff = 0.0;
          lsetoff = Math.min(ltcginc, ltcgsetoff);
          ssetoff = Math.min(ltcginc - lsetoff, stcgsetoff);
          bfsetoff = lsetoff + ssetoff;
          return bfsetoff;
        }
      },
"ScheduleBFLA.LTCG12_5Per.IncBFLA.IncOfCurYrAfterSetOffBFLosses": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleBFLA.LTCG12_5Per.IncBFLA.IncOfCurYrUndHeadFromCYLA') - this.jsonService.getData('ScheduleBFLA.LTCG12_5Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff'));
        return sum;
      },
"ScheduleBFLA.LTCG12_5Per.IncBFLA.IncOfCurYrUndHeadFromCYLA": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.IncOfCurYrAfterSetOff');
        return sum;
      },
"ScheduleBFLA.LTCGDTAARate.IncBFLA.BFlossPrevYrUndSameHeadSetoff": elem => {
        if (this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "") {
          var bfsetoff = 0.0;
          var bflaltcgsetoff = 0.0;
          var bflatwelvefivepinc = 0.0;
          bflaltcgsetoff = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalLTCGPTILossCF');
          var bflastcgsetoff = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalSTCGPTILossCF');
          var bflaordersetoff = 0.0;
          var stcgsetoff = 0.0;
          bflaordersetoff = this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCGAppRate.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCG20Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCGDTAARate.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
          stcgsetoff = Math.max(0, bflastcgsetoff - bflaordersetoff);
          var ltcgordersetoff = this.jsonService.getData('ScheduleBFLA.LTCG12_5Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
          var ltcgsetoff = 0.0;
          var setoff = 0.0;
          var ssetoff = 0.0;
          var ltcgIncome = this.jsonService.getData('ScheduleBFLA.LTCG12_5Per.IncBFLA.IncOfCurYrUndHeadFromCYLA');
          ltcgsetoff = Math.max(0, bflaltcgsetoff - ltcgordersetoff);
          setoff = Math.min(Math.max(0, ltcgIncome - bflaltcgsetoff), stcgsetoff);
          stcgsetoff = Math.max(0, stcgsetoff - setoff);
          var ltcginc = this.jsonService.getData('ScheduleBFLA.LTCGDTAARate.IncBFLA.IncOfCurYrUndHeadFromCYLA');
          var lsetoff = 0.0;
          lsetoff = Math.min(ltcginc, ltcgsetoff);
          ssetoff = Math.min(ltcginc - lsetoff, stcgsetoff);
          bfsetoff = lsetoff + ssetoff;
          return bfsetoff;
        }
      },
"ScheduleBFLA.LTCGDTAARate.IncBFLA.IncOfCurYrAfterSetOffBFLosses": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleBFLA.LTCGDTAARate.IncBFLA.IncOfCurYrUndHeadFromCYLA') - this.jsonService.getData('ScheduleBFLA.LTCGDTAARate.IncBFLA.BFlossPrevYrUndSameHeadSetoff'));
        return sum;
      },
"ScheduleBFLA.LTCGDTAARate.IncBFLA.IncOfCurYrUndHeadFromCYLA": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.LTCGDTAARate.IncCYLA.IncOfCurYrAfterSetOff');
        return sum;
      },
"ScheduleBFLA.OthSrcExclRaceHorse.IncBFLA.IncOfCurYrAfterSetOffBFLosses": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleBFLA.OthSrcExclRaceHorse.IncBFLA.IncOfCurYrUndHeadFromCYLA');
        if (parseFloat(elem.value) != sum) {
          this.jsonService.globalVariables.set("recomputeOS3c", true);
        }
        return sum;
      },
"ScheduleBFLA.OthSrcExclRaceHorse.IncBFLA.IncOfCurYrUndHeadFromCYLA": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.IncOfCurYrAfterSetOff');
        return sum;
      },
"ScheduleBFLA.OthSrcRaceHorse.IncBFLA.BFlossPrevYrUndSameHeadSetoff": elem => {
        var bflaos = 0.0;
        var bflaossetoff = 0.0;
        var bflaosinc = 0.0;
        bflaossetoff = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.OthSrcLossRaceHorseCF');
        bflaosinc = this.jsonService.getData('ScheduleBFLA.OthSrcRaceHorse.IncBFLA.IncOfCurYrUndHeadFromCYLA');
        bflaos = Math.min(bflaosinc, bflaossetoff);
        return bflaos;
      },
"ScheduleBFLA.OthSrcRaceHorse.IncBFLA.IncOfCurYrAfterSetOffBFLosses": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleBFLA.OthSrcRaceHorse.IncBFLA.IncOfCurYrUndHeadFromCYLA') - this.jsonService.getData('ScheduleBFLA.OthSrcRaceHorse.IncBFLA.BFlossPrevYrUndSameHeadSetoff'));
        return sum;
      },
"ScheduleBFLA.OthSrcRaceHorse.IncBFLA.IncOfCurYrUndHeadFromCYLA": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.IncOfCurYrAfterSetOff');
        return sum;
      },
"ScheduleBFLA.STCG20Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff": elem => {
        if (this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "") {
          var bflatwenty = 0.0;
          var bflastcgsetoff = 0.0;
          var bflatwentyinc = 0.0;
          bflastcgsetoff = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalSTCGPTILossCF');
          var bflaordersetoff = this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCGAppRate.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
          bflastcgsetoff = Math.max(0, bflastcgsetoff - bflaordersetoff);
          bflatwentyinc = this.jsonService.getData('ScheduleBFLA.STCG20Per.IncBFLA.IncOfCurYrUndHeadFromCYLA');
          bflatwenty = Math.min(bflatwentyinc, bflastcgsetoff);
          return bflatwenty;
        }
      },
"ScheduleBFLA.STCG20Per.IncBFLA.IncOfCurYrAfterSetOffBFLosses": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleBFLA.STCG20Per.IncBFLA.IncOfCurYrUndHeadFromCYLA') - this.jsonService.getData('ScheduleBFLA.STCG20Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff'));
        return sum;
      },
"ScheduleBFLA.STCG20Per.IncBFLA.IncOfCurYrUndHeadFromCYLA": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.IncOfCurYrAfterSetOff');
        return sum;
      },
"ScheduleBFLA.STCG30Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff": elem => {
        if (this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "") {
          var bflathirtyp = 0.0;
          var bflastcgsetoff = 0.0;
          var bflathirtypinc = 0.0;
          bflastcgsetoff = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalSTCGPTILossCF');
          bflathirtypinc = this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.IncOfCurYrUndHeadFromCYLA');
          bflathirtyp = Math.min(bflathirtypinc, bflastcgsetoff);
          return bflathirtyp;
        }
      },
"ScheduleBFLA.STCG30Per.IncBFLA.IncOfCurYrAfterSetOffBFLosses": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.IncOfCurYrUndHeadFromCYLA') - this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff'));
        return sum;
      },
"ScheduleBFLA.STCG30Per.IncBFLA.IncOfCurYrUndHeadFromCYLA": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.IncOfCurYrAfterSetOff');
        return sum;
      },
"ScheduleBFLA.STCGAppRate.IncBFLA.BFlossPrevYrUndSameHeadSetoff": elem => {
        if (this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "") {
          var bflaapprt = 0.0;
          var bflastcgsetoff = 0.0;
          var bflaapprtinc = 0.0;
          bflastcgsetoff = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalSTCGPTILossCF');
          var bflaordersetoff = this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
          bflastcgsetoff = Math.max(0, bflastcgsetoff - bflaordersetoff);
          bflaapprtinc = this.jsonService.getData('ScheduleBFLA.STCGAppRate.IncBFLA.IncOfCurYrUndHeadFromCYLA');
          bflaapprt = Math.min(bflaapprtinc, bflastcgsetoff);
          return bflaapprt;
        }
      },
"ScheduleBFLA.STCGAppRate.IncBFLA.IncOfCurYrAfterSetOffBFLosses": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleBFLA.STCGAppRate.IncBFLA.IncOfCurYrUndHeadFromCYLA') - this.jsonService.getData('ScheduleBFLA.STCGAppRate.IncBFLA.BFlossPrevYrUndSameHeadSetoff'));
        return sum;
      },
"ScheduleBFLA.STCGAppRate.IncBFLA.IncOfCurYrUndHeadFromCYLA": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.IncOfCurYrAfterSetOff');
        return sum;
      },
"ScheduleBFLA.STCGDTAARate.IncBFLA.BFlossPrevYrUndSameHeadSetoff": elem => {
        if (this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleBFLA.EditAutopoulatedDetail') == "") {
          var bfsetoff = 0.0;
          var bflastcgsetoff = 0.0;
          var bflafifteeninc = 0.0;
          var ltcgIncome = 0.0;
          var stcgsetoff = 0.0;
          var sIncome = 0.0;
          bflastcgsetoff = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalSTCGPTILossCF');
          var bflaltcgsetoff = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalLTCGPTILossCF');
          var bflaordersetoff = this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCGAppRate.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCG20Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
          stcgsetoff = Math.max(0, bflastcgsetoff - bflaordersetoff);
          if (stcgsetoff > 0) {
            ltcgIncome = this.jsonService.getData('ScheduleBFLA.LTCG12_5Per.IncBFLA.IncOfCurYrUndHeadFromCYLA');
            var setoff = 0.0;
            var ssetoff = 0.0;
            var lsetoff = 0.0;
            lsetoff = Math.min(ltcgIncome, bflaltcgsetoff);
            setoff = Math.min(stcgsetoff, Math.max(ltcgIncome - lsetoff, 0));
            ssetoff = Math.max(0, stcgsetoff - setoff);
            sIncome = this.jsonService.getData('ScheduleBFLA.STCGDTAARate.IncBFLA.IncOfCurYrUndHeadFromCYLA');
            bfsetoff = Math.min(sIncome, ssetoff);
          }
          return bfsetoff;
        }
      },
"ScheduleBFLA.STCGDTAARate.IncBFLA.IncOfCurYrAfterSetOffBFLosses": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleBFLA.STCGDTAARate.IncBFLA.IncOfCurYrUndHeadFromCYLA') - this.jsonService.getData('ScheduleBFLA.STCGDTAARate.IncBFLA.BFlossPrevYrUndSameHeadSetoff'));
        return sum;
      },
"ScheduleBFLA.STCGDTAARate.IncBFLA.IncOfCurYrUndHeadFromCYLA": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.STCGDTAARate.IncCYLA.IncOfCurYrAfterSetOff');
        return sum;
      },
"ScheduleBFLA.Salary.IncBFLA.IncOfCurYrAfterSetOffBFLosses": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleBFLA.Salary.IncBFLA.IncOfCurYrUndHeadFromCYLA');
        return sum;
      },
"ScheduleBFLA.Salary.IncBFLA.IncOfCurYrUndHeadFromCYLA": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.IncOfCurYrAfterSetOff');
        return sum;
      },
"ScheduleBFLA.TotalBFLossSetOff.TotBFLossSetoff": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCG20Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.LTCGDTAARate.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCGAppRate.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.OthSrcRaceHorse.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCGDTAARate.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.LTCG12_5Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        return sum;
      },
"ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.OthSrcLossRaceHorseCF": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleBFLA.OthSrcRaceHorse.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        return sum;
      },
"ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalHPPTILossCF": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        return sum;
      },
"ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalLTCGPTILossCF": elem => {
        var ltcgamount = 0.0;
        ltcgamount = this.jsonService.getData('ScheduleBFLA.LTCG12_5Per.IncBFLA.IncOfCurYrUndHeadFromCYLA') + this.jsonService.getData('ScheduleBFLA.LTCGDTAARate.IncBFLA.IncOfCurYrUndHeadFromCYLA');
        var ltcgloss = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalLTCGPTILossCF');
        return Math.min(ltcgamount, ltcgloss);
      },
"ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalSTCGPTILossCF": elem => {
        var adjloss = 0.0;
        var shortloss = this.jsonService.getData('ScheduleBFLA.STCG20Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCGAppRate.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.STCGDTAARate.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        var longloss = this.jsonService.getData('ScheduleBFLA.LTCG12_5Per.IncBFLA.BFlossPrevYrUndSameHeadSetoff') + this.jsonService.getData('ScheduleBFLA.LTCGDTAARate.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        adjloss += shortloss + Math.max(longloss - this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalLTCGPTILossCF'), 0);
        return Math.min(adjloss, this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalSTCGPTILossCF'));
      },
"ScheduleCFL.CurrentAYloss.LossSummaryDetail.OthSrcLossRaceHorseCF": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 12 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 13 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 16 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 20 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 21) {
          var sum = 0.0;
          if (this.jsonService.getData('ScheduleOS.IncFromOwnHorse.BalanceOwnRaceHorse') < 0) {
            sum = -1 * this.jsonService.getData('ScheduleOS.IncFromOwnHorse.BalanceOwnRaceHorse');
          }
          return sum;
        }
      },
"ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalHPPTILossCF": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 12 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 13 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 16 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 20 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 21) {
          var sum = 0.0;
          sum = this.jsonService.getData('ScheduleCYLA.LossRemAftSetOff.BalHPlossCurYrAftSetoff');
          return sum;
        }
      },
"ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalLTCGPTILossCF": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 12 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 13 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 16 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 20 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 21) {
          var sum = 0.0;
          sum = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.LtclSetOff12_5Per') + this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.LtclSetOffDTAARate');
          return sum;
        }
      },
"ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalSTCGPTILossCF": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 12 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 13 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 16 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 20 && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 21) {
          var sum = 0.0;
          sum = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.StclSetoff20Per') + this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.StclSetoff30Per') + this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.StclSetoffAppRate') + this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.StclSetoffDTAARate');
          return sum;
        }
      },
"ScheduleCFL.ScheduleCFL_TE772": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE773": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE774": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
        //ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalLTCGPTILossCF
      },
"ScheduleCFL.ScheduleCFL_TE780": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE781": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE782": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE790": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE791": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE792": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE800": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE801": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE802": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE810": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE811": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE812": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE813": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleBFLA.OthSrcRaceHorse.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE820": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE821": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE822": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE823": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleBFLA.OthSrcRaceHorse.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE830": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleBFLA.HP.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrevYrToAY.CarryFwdLossDetail.TotalHPPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE831": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrevYrToAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE832": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrevYrToAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE833": elem => {
        var sum = 0.0;
        var bfla = 0.0;
        bfla += this.jsonService.getData('ScheduleBFLA.OthSrcRaceHorse.IncBFLA.BFlossPrevYrUndSameHeadSetoff');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF');
        bfla -= this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF');
        bfla = Math.max(0, bfla);
        sum += this.jsonService.getData('ScheduleCFL.LossCFFromPrevYrToAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF');
        sum -= bfla;
        return Math.max(0, sum);
      },
"ScheduleCFL.ScheduleCFL_TE840": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalHPPTILossCF');
        return sum;
      },
"ScheduleCFL.ScheduleCFL_TE841": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalSTCGPTILossCF');
        return sum;
      },
"ScheduleCFL.ScheduleCFL_TE842": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalLTCGPTILossCF');
        return sum;
      },
"ScheduleCFL.ScheduleCFL_TE843": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.OthSrcLossRaceHorseCF');
        return sum;
      },
"ScheduleCFL.TotalLossCFSummary.LossSummaryDetail.OthSrcLossRaceHorseCF": elem => {
        var sum = 0.0;
        var adjustedField = this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.OthSrcLossRaceHorseCF');
        var totalField = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.OthSrcLossRaceHorseCF');
        var currYearLoss = this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.OthSrcLossRaceHorseCF');
        var firstyearloss = this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF');
        sum = Math.max(0, totalField - adjustedField + currYearLoss - Math.max(0, firstyearloss - adjustedField));
        return sum;
      },
"ScheduleCFL.TotalLossCFSummary.LossSummaryDetail.TotalHPPTILossCF": elem => {
        var sum = 0.0;
        var adjustedField = this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalHPPTILossCF');
        var totalField = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalHPPTILossCF');
        var currYearLoss = this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalHPPTILossCF');
        var firstyearloss = this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF');
        sum = Math.max(0, totalField - adjustedField + currYearLoss - Math.max(0, firstyearloss - adjustedField));
        return sum;
      },
"ScheduleCFL.TotalLossCFSummary.LossSummaryDetail.TotalLTCGPTILossCF": elem => {
        var sum = 0.0;
        var adjustedField = this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalLTCGPTILossCF');
        var totalField = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalLTCGPTILossCF');
        var currYearLoss = this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalLTCGPTILossCF');
        var firstyearloss = this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        sum = Math.max(0, totalField - adjustedField + currYearLoss - Math.max(0, firstyearloss - adjustedField));
        return sum;
      },
"ScheduleCFL.TotalLossCFSummary.LossSummaryDetail.TotalSTCGPTILossCF": elem => {
        var sum = 0.0;
        var adjustedField = this.jsonService.getData('ScheduleCFL.AdjTotBFLossInBFLA.LossSummaryDetail.TotalSTCGPTILossCF');
        var totalField = this.jsonService.getData('ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalSTCGPTILossCF');
        var currYearLoss = this.jsonService.getData('ScheduleCFL.CurrentAYloss.LossSummaryDetail.TotalSTCGPTILossCF');
        var firstyearloss = this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        sum = Math.max(0, totalField - adjustedField + currYearLoss - Math.max(0, firstyearloss - adjustedField));
        return sum;
      },
"ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.OthSrcLossRaceHorseCF": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrevYrToAY.CarryFwdLossDetail.OthSrcLossRaceHorseCF');
        return sum;
      },
"ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalHPPTILossCF": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalHPPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrevYrToAY.CarryFwdLossDetail.TotalHPPTILossCF');
        return sum;
      },
"ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalLTCGPTILossCF": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalLTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrevYrToAY.CarryFwdLossDetail.TotalLTCGPTILossCF');
        return sum;
      },
"ScheduleCFL.TotalOfBFLossesEarlierYrs.LossSummaryDetail.TotalSTCGPTILossCF": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCFL.LossCFFromPrev2ndYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev3rdYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev4thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev5thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev6thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev7thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrev8thYearFromAY.CarryFwdLossDetail.TotalSTCGPTILossCF') + this.jsonService.getData('ScheduleCFL.LossCFFromPrevYrToAY.CarryFwdLossDetail.TotalSTCGPTILossCF');
        return sum;
      },
"ScheduleCGFor23.CurrYrLosses.InLossSetOff.LtclSetOff12_5Per": elem => {
        var sum = 0;
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.TotalLTCGImmblPrprty');
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Proviso112Applicabledtls")) {
              if (this.jsonService.checkProperty(tempElem1.Proviso112Applicabledtls, "CapgainonAssets")) {
                sum += tempElem1.Proviso112Applicabledtls.CapgainonAssets;
              }
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleOfEquityShareUs112A.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIProvisoSec48.BalanceCG');
        var tempArr2 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            if (this.jsonService.checkProperty(tempElem2, "CapgainonAssets")) {
              sum += tempElem2.CapgainonAssets;
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleOfEquityShareUs112A.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleofForeignAsset.BalonSpeciAsset');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.TotalAmtDeemedLtcg');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.PassThrIncNatureLTCGUs112A12_5Per');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.PassThrIncNatureLTCG12_5Per');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.CapitalLossBuyBackShares.TotalCapitalLossBuyBackShares');
        var sum2 = 0.0;
        var tempArr3 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
        if (tempArr3 != undefined) {
          for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
            var tempElem3 = tempArr3[itQ3];
            var elem = tempElem3;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || elem.TaxRescertifiedFlag == "Y") {
              if (elem.ItemNoincl == "B1g" || elem.ItemNoincl == "B2e_112(1)" || elem.ItemNoincl == "B2e_115ACA" || elem.ItemNoincl == "B3c_112A" || elem.ItemNoincl == "B4ciii" || elem.ItemNoincl == "B5e_112(1)(c)" || elem.ItemNoincl == "B5e_115AC" || elem.ItemNoincl == "B5e_115AD" || elem.ItemNoincl == "B6c_115AD(1)(iii)_proviso" || elem.ItemNoincl == "B7c" || elem.ItemNoincl == "B8e" || elem.ItemNoincl == "B9" || elem.ItemNoincl == "B10a1" || elem.ItemNoincl == "B10a2") {
                if (this.jsonService.checkProperty(elem, "DTAAamt")) {
                  sum2 += elem.DTAAamt;
                }
              }
            }
          }
        }
        var out = 0.0;
        out = Math.abs(Math.min(0, sum - sum2));
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InLossSetOff.LtclSetOffDTAARate": elem => {
        var val = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.TotalAmtTaxUsDTAALtcg');
        var out = 0.0;
        out = Math.abs(Math.min(0, val));
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff20Per": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "EquityMFonSTTDtls")) {
              if (this.jsonService.checkProperty(tempElem1.EquityMFonSTTDtls, "CapgainonAssets")) {
                sum += tempElem1.EquityMFonSTTDtls.CapgainonAssets;
              }
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRITransacSec48Dtl.NRItaxSTTPaid');
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCG20Per');
        var tempArr2 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.CapitalLossBuyBackShares.CapitalLossBuyBackSharesDtls');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var arr = tempElem2;
            if (arr.Rate == "STL20" && arr.Amount != 0) {
              if (this.jsonService.checkProperty(arr, "Amount")) {
                sum += arr.Amount;
              }
              break;
            }
          }
        }
        var sum2 = 0.0;
        var tempArr3 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
        if (tempArr3 != undefined) {
          for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
            var tempElem3 = tempArr3[itQ3];
            var elem = tempElem3;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || elem.TaxRescertifiedFlag == "Y") {
              if (elem.ItemNoincl == "A2e_111A" || elem.ItemNoincl == "A2e_115AD" || elem.ItemNoincl == "A3a" || elem.ItemNoincl == "A7a_20%") {
                if (this.jsonService.checkProperty(elem, "DTAAamt")) {
                  sum2 += elem.DTAAamt;
                }
              }
            }
          }
        }
        var out = 0.0;
        out = Math.abs(Math.min(0, sum - sum2));
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff30Per": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCG30Per');
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.CapitalLossBuyBackShares.CapitalLossBuyBackSharesDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (arr.Rate == "STL30" && arr.Amount != 0) {
              if (this.jsonService.checkProperty(arr, "Amount")) {
                sum += arr.Amount;
              }
              break;
            }
          }
        }
        var sum2 = 0.0;
        var tempArr2 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var elem = tempElem2;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || elem.TaxRescertifiedFlag == "Y") {
              if (elem.ItemNoincl == "A4e" || elem.ItemNoincl == "A7b") {
                if (this.jsonService.checkProperty(elem, "DTAAamt")) {
                  sum2 += elem.DTAAamt;
                }
              }
            }
          }
        }
        var out = 0.0;
        out = Math.abs(Math.min(0, sum - sum2));
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffAppRate": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "STCGonImmvblPrprty")) {
              sum += tempElem1.STCGonImmvblPrprty;
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRITransacSec48Dtl.NRItaxSTTNotPaid');
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.TotalAmtDeemedStcg');
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCGAppRate');
        var tempArr2 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.CapitalLossBuyBackShares.CapitalLossBuyBackSharesDtls');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var arr = tempElem2;
            if (arr.Rate == "STLAR" && arr.Amount != 0) {
              if (this.jsonService.checkProperty(arr, "Amount")) {
                sum += arr.Amount;
              }
              break;
            }
          }
        }
        var sum2 = 0.0;
        var tempArr3 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
        if (tempArr3 != undefined) {
          for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
            var tempElem3 = tempArr3[itQ3];
            var elem = tempElem3;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || elem.TaxRescertifiedFlag == "Y") {
              if (elem.ItemNoincl == "A1e" || elem.ItemNoincl == "A3b" || elem.ItemNoincl == "A5e" || elem.ItemNoincl == "A6" || elem.ItemNoincl == "A7c") {
                if (this.jsonService.checkProperty(elem, "DTAAamt")) {
                  sum2 += elem.DTAAamt;
                }
              }
            }
          }
        }
        var out = 0.0;
        out = Math.abs(Math.min(0, sum - sum2));
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffDTAARate": elem => {
        var val = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.TotalAmtTaxUsDTAAStcg');
        var out = 0.0;
        out = Math.abs(Math.min(0, val));
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYearIncome": elem => {
        var sum = 0;
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.TotalLTCGImmblPrprty');
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Proviso112Applicabledtls")) {
              if (this.jsonService.checkProperty(tempElem1.Proviso112Applicabledtls, "CapgainonAssets")) {
                sum += tempElem1.Proviso112Applicabledtls.CapgainonAssets;
              }
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleOfEquityShareUs112A.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIProvisoSec48.BalanceCG');
        var tempArr2 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            if (this.jsonService.checkProperty(tempElem2, "CapgainonAssets")) {
              sum += tempElem2.CapgainonAssets;
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleOfEquityShareUs112A.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleofForeignAsset.BalonSpeciAsset');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.TotalAmtDeemedLtcg');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.PassThrIncNatureLTCGUs112A12_5Per');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.PassThrIncNatureLTCG12_5Per');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.CapitalLossBuyBackShares.TotalCapitalLossBuyBackShares');
        var sum2 = 0.0;
        var tempArr3 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
        if (tempArr3 != undefined) {
          for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
            var tempElem3 = tempArr3[itQ3];
            var elem = tempElem3;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || elem.TaxRescertifiedFlag == "Y") {
              if (elem.ItemNoincl == "B1g" || elem.ItemNoincl == "B2e_112(1)" || elem.ItemNoincl == "B2e_115ACA" || elem.ItemNoincl == "B3c_112A" || elem.ItemNoincl == "B4ciii" || elem.ItemNoincl == "B5e_112(1)(c)" || elem.ItemNoincl == "B5e_115AC" || elem.ItemNoincl == "B5e_115AD" || elem.ItemNoincl == "B6c_115AD(1)(iii)_proviso" || elem.ItemNoincl == "B7c" || elem.ItemNoincl == "B8e" || elem.ItemNoincl == "B9" || elem.ItemNoincl == "B10a1" || elem.ItemNoincl == "B10a2") {
                if (this.jsonService.checkProperty(elem, "DTAAamt")) {
                  sum2 += elem.DTAAamt;
                }
              }
            }
          }
        }
        var out = 0.0;
        out = Math.max(0, sum - sum2);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYrCapGain": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.LtclSetOff12_5Per')
        var sum = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYearIncome');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffDTAARate');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.LtclSetOffDTAARate');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate');
        return Math.max(sum, 0);
      },
"ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.LtclSetOffDTAARate": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.LtclSetOffDTAARate'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffDTAARate'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYearIncome'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffDTAARate": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffDTAARate'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYearIncome": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.TotalAmtTaxUsDTAALtcg');
        var out = 0.0;
        out = Math.max(0, sum);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYrCapGain": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.LtclSetOffDTAARate')
        var sum = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYearIncome');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.LtclSetOff12_5Per');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff20Per');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffAppRate');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffDTAARate');
        return Math.max(sum, 0);
      },
"ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.LtclSetOff12_5Per": elem => {
        var sum = 0.0;
        var flag = false;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.LtclSetOff12_5Per'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffAppRate'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff20Per": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff20Per'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffAppRate'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff30Per'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYearIncome'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffAppRate": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoffAppRate'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffDTAARate": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffDTAARate'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.LtclSetOff12_5Per'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYearIncome": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "EquityMFonSTTDtls")) {
              if (this.jsonService.checkProperty(tempElem1.EquityMFonSTTDtls, "CapgainonAssets")) {
                sum += tempElem1.EquityMFonSTTDtls.CapgainonAssets;
              }
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRITransacSec48Dtl.NRItaxSTTPaid');
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCG20Per');
        var tempArr2 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.CapitalLossBuyBackShares.CapitalLossBuyBackSharesDtls');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var arr = tempElem2;
            if (arr.Rate == "STL20" && arr.Amount != 0) {
              if (this.jsonService.checkProperty(arr, "Amount")) {
                sum += arr.Amount;
              }
              break;
            }
          }
        }
        var sum2 = 0.0;
        var tempArr3 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
        if (tempArr3 != undefined) {
          for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
            var tempElem3 = tempArr3[itQ3];
            var elem = tempElem3;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || elem.TaxRescertifiedFlag == "Y") {
              if (elem.ItemNoincl == "A2e_111A" || elem.ItemNoincl == "A2e_115AD" || elem.ItemNoincl == "A3a" || elem.ItemNoincl == "A7a_20%") {
                if (this.jsonService.checkProperty(elem, "DTAAamt")) {
                  sum2 += elem.DTAAamt;
                }
              }
            }
          }
        }
        var out = 0.0;
        out = Math.max(0, sum - sum2);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYrCapGain": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.LtclSetOffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.LtclSetOff12_5Per')
        var sum = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYearIncome');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffDTAARate');
        return Math.max(sum, 0);
      },
"ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYearIncome'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffDTAARate": elem => {
        var sum = 0.0;
        var flag = false;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoffDTAARate'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYearIncome": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCG30Per');
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.CapitalLossBuyBackShares.CapitalLossBuyBackSharesDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (arr.Rate == "STL30" && arr.Amount != 0) {
              if (this.jsonService.checkProperty(arr, "Amount")) {
                sum += arr.Amount;
              }
              break;
            }
          }
        }
        var sum2 = 0.0;
        var tempArr2 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var elem = tempElem2;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || elem.TaxRescertifiedFlag == "Y") {
              if (elem.ItemNoincl == "A4e" || elem.ItemNoincl == "A7b") {
                if (this.jsonService.checkProperty(elem, "DTAAamt")) {
                  sum2 += elem.DTAAamt;
                }
              }
            }
          }
        }
        var out = 0.0;
        out = Math.max(0, sum - sum2);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYrCapGain": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.LtclSetOffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.LtclSetOff12_5Per')
        var sum = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYearIncome');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate');
        return Math.max(sum, 0);
      },
"ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff20Per'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffAppRate'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYearIncome'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffDTAARate'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYearIncome": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "STCGonImmvblPrprty")) {
              sum += tempElem1.STCGonImmvblPrprty;
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRITransacSec48Dtl.NRItaxSTTNotPaid');
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.TotalAmtDeemedStcg');
        sum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCGAppRate');
        var tempArr2 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.CapitalLossBuyBackShares.CapitalLossBuyBackSharesDtls');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var arr = tempElem2;
            if (arr.Rate == "STLAR" && arr.Amount != 0) {
              if (this.jsonService.checkProperty(arr, "Amount")) {
                sum += arr.Amount;
              }
              break;
            }
          }
        }
        var sum2 = 0.0;
        var tempArr3 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
        if (tempArr3 != undefined) {
          for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
            var tempElem3 = tempArr3[itQ3];
            var elem = tempElem3;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || elem.TaxRescertifiedFlag == "Y") {
              if (elem.ItemNoincl == "A1e" || elem.ItemNoincl == "A3b" || elem.ItemNoincl == "A5e" || elem.ItemNoincl == "A6" || elem.ItemNoincl == "A7c") {
                if (this.jsonService.checkProperty(elem, "DTAAamt")) {
                  sum2 += elem.DTAAamt;
                }
              }
            }
          }
        }
        var out = 0.0;
        out = Math.max(0, sum - sum2);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYrCapGain": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.LtclSetOffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.LtclSetOff12_5Per')
        var sum = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYearIncome');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoffDTAARate');
        return Math.max(sum, 0);
      },
"ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per": elem => {
        var sum = 0.0;
        var flag = false;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per": elem => {
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          var sum = 0.0;
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff30Per'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYearIncome'));
          return sum;
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoffDTAARate": elem => {
        var sum = 0.0;
        var flag = false;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYearIncome": elem => {
        var val = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.TotalAmtTaxUsDTAAStcg');
        var out = 0.0;
        out = Math.max(0, val);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYrCapGain": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.LtclSetOffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff20Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffAppRate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffDTAARate')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.LtclSetOff12_5Per')
        var sum = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYearIncome');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff20Per');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff30Per');
        sum -= this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoffAppRate');
        return Math.max(sum, 0);
      },
"ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff20Per": elem => {
        var sum = 0.0;
        var flag = false;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoffAppRate'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff30Per": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYearIncome'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoffAppRate": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCGFor23.EditAutopoulatedDetail') == "") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate'), this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYearIncome') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff30Per'));
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.LtclSetOff12_5Per": elem => {
        var diff = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.LtclSetOff12_5Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.TotLossSetOff.LtclSetOff12_5Per');
        var out = 0.0;
        out = Math.max(0, diff);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.LtclSetOffDTAARate": elem => {
        var diff = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.LtclSetOffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.TotLossSetOff.LtclSetOffDTAARate');
        var out = 0.0;
        out = Math.max(0, diff);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.StclSetoff20Per": elem => {
        var diff = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff20Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.TotLossSetOff.StclSetoff20Per');
        var out = 0.0;
        out = Math.max(0, diff);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.StclSetoff30Per": elem => {
        var diff = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoff30Per') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.TotLossSetOff.StclSetoff30Per');
        var out = 0.0;
        out = Math.max(0, diff);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.StclSetoffAppRate": elem => {
        var diff = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffAppRate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.TotLossSetOff.StclSetoffAppRate');
        var out = 0.0;
        out = Math.max(0, diff);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.LossRemainSetOff.StclSetoffDTAARate": elem => {
        var diff = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLossSetOff.StclSetoffDTAARate') - this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.TotLossSetOff.StclSetoffDTAARate');
        var out = 0.0;
        out = Math.max(0, diff);
        return out;
      },
"ScheduleCGFor23.CurrYrLosses.TotLossSetOff.LtclSetOff12_5Per": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYrCapGain')
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.LtclSetOff12_5Per');
        return sum;
      },
"ScheduleCGFor23.CurrYrLosses.TotLossSetOff.LtclSetOffDTAARate": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYrCapGain')
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.LtclSetOffDTAARate');
        return sum;
      },
"ScheduleCGFor23.CurrYrLosses.TotLossSetOff.StclSetoff20Per": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYrCapGain')
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoff20Per') + this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff20Per') + this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff20Per') + this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff20Per') + this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff20Per');
        return sum;
      },
"ScheduleCGFor23.CurrYrLosses.TotLossSetOff.StclSetoff30Per": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYrCapGain')
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoff30Per');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoff30Per');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoff30Per');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoff30Per');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoff30Per');
        return sum;
      },
"ScheduleCGFor23.CurrYrLosses.TotLossSetOff.StclSetoffAppRate": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYrCapGain')
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffAppRate');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffAppRate');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.StclSetoffAppRate');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffAppRate');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffAppRate');
        return sum;
      },
"ScheduleCGFor23.CurrYrLosses.TotLossSetOff.StclSetoffDTAARate": elem => {
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYrCapGain')
        //this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYrCapGain')
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.StclSetoffDTAARate');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.StclSetoffDTAARate');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.StclSetoffDTAARate');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.StclSetoffDTAARate');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.StclSetoffDTAARate');
        return sum;
      },
"ScheduleCGFor23.DeducClaimInfo.TotDeductClaim": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.DeducClaimInfo.DeducClaimDtlsUs54');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "AmtDeducted")) {
              sum += tempElem1.AmtDeducted;
            }
          }
        }
        var tempArr2 = this.jsonService.getData('ScheduleCGFor23.DeducClaimInfo.DeducClaimDtlsUs54B');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            if (this.jsonService.checkProperty(tempElem2, "AmtDeducted")) {
              sum += tempElem2.AmtDeducted;
            }
          }
        }
        var tempArr3 = this.jsonService.getData('ScheduleCGFor23.DeducClaimInfo.DeducClaimDtlsUs54EC');
        if (tempArr3 != undefined) {
          for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
            var tempElem3 = tempArr3[itQ3];
            if (this.jsonService.checkProperty(tempElem3, "AmtDeducted")) {
              sum += tempElem3.AmtDeducted;
            }
          }
        }
        var tempArr4 = this.jsonService.getData('ScheduleCGFor23.DeducClaimInfo.DeducClaimDtlsUs54F');
        if (tempArr4 != undefined) {
          for (let itQ4 = 0; itQ4 < tempArr4.length; itQ4++) {
            var tempElem4 = tempArr4[itQ4];
            if (this.jsonService.checkProperty(tempElem4, "AmtDeducted")) {
              sum += tempElem4.AmtDeducted;
            }
          }
        }
        var tempArr5 = this.jsonService.getData('ScheduleCGFor23.DeducClaimInfo.DeducClaimDtlsUs115F');
        if (tempArr5 != undefined) {
          for (let itQ5 = 0; itQ5 < tempArr5.length; itQ5++) {
            var tempElem5 = tempArr5[itQ5];
            if (this.jsonService.checkProperty(tempElem5, "AmtDeducted")) {
              sum += tempElem5.AmtDeducted;
            }
          }
        }
        return sum;
      },
"ScheduleCGFor23.IncmFromVDATrnsf": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleVDA.TotIncCapGain');
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls.ApplicableRate": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls.' + selfIndex.toString() + '.TaxRescertifiedFlag') == "Y" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "RES" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NOR") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls.' + selfIndex.toString() + '.RateAsPerTreaty'), this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls.' + selfIndex.toString() + '.RateAsPerITAct'));
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.BalanceCG": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var a = 0.0;
        a = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.' + selfIndex.toString() + '.FullConsideration');
        var b = 0.0;
        b = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.' + selfIndex.toString() + '.DeductSec48.TotalDedn');
        sum = a - b;
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.CapgainonAssets": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var a = 0.0;
        a = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.' + selfIndex.toString() + '.BalanceCG');
        var b = 0.0;
        b = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.' + selfIndex.toString() + '.DeductionUs54F');
        if (a < 0) {
          sum = a;
          return sum;
        } else {
          sum = Math.max(0, a - b);
          return sum;
        }
      },
"ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.DeductSec48.TotalDedn": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var a = 0.0;
        a = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.' + selfIndex.toString() + '.DeductSec48.AquisitCost');
        var b = 0.0;
        b = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.' + selfIndex.toString() + '.DeductSec48.ImproveCost');
        var c = 0.0;
        c = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.' + selfIndex.toString() + '.DeductSec48.ExpOnTrans');
        sum = a + b + c;
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.FullConsideration": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var a = 0.0;
        a = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.' + selfIndex.toString() + '.FullValueConsdSec50CA');
        var b = 0.0;
        b = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.' + selfIndex.toString() + '.FullValueConsdOthUnqshr');
        sum = a + b;
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.FullValueConsdSec50CA": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var a = 0.0;
        a = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.' + selfIndex.toString() + '.FullValueConsdRecvUnqshr');
        var b = 0.0;
        b = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls.' + selfIndex.toString() + '.FairMrktValueUnqshr');
        sum = Math.max(a, b);
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.NRIProvisoSec48.BalanceCG": elem => {
        var sum = 0.0;
        var sl5a = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIProvisoSec48.LTCGWithoutBenefit');
        var sl5b = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIProvisoSec48.DeductionUs54F');
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI" || this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y") {
          if (sl5a < 0) {
            sum = sl5a;
          } else {
            sum = Math.max(0, sl5a - sl5b);
          }
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.NRISaleOfEquityShareUs112A.BalanceCG": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule115AD.TotalBalance115AD');
        return Math.round(sum);
      },
"ScheduleCGFor23.LongTermCapGain23.NRISaleOfEquityShareUs112A.CapgainonAssets": elem => {
        var sl7a = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleOfEquityShareUs112A.BalanceCG');
        var sl7b = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleOfEquityShareUs112A.DeductionUs54F');
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI" || this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y") {
          if (sl7a < 0) {
            sum = sl7a;
          } else {
            sum = Math.max(0, sl7a - sl7b);
          }
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.NRISaleOfEquityShareUs112A.DeductionUs54F": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI" || this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y") {} else {
          return sum;
        }
      },
"ScheduleCGFor23.LongTermCapGain23.NRISaleofForeignAsset.BalonSpeciAsset": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI" || this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y") {
          var sum = 0.0;
          var a = 0.0;
          a = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleofForeignAsset.SaleonSpecAsset');
          var b = 0.0;
          b = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleofForeignAsset.DednSpecAssetus115');
          if (a <= 0) {
            sum = a;
            return sum;
          } else {
            sum = Math.max(0, a - b);
            return sum;
          }
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.PassThrIncNatureLTCG": elem => {
        var sum = 0.0;
        var a = 0.0;
        a = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.PassThrIncNatureLTCG12_5Per');
        var b = 0.0;
        b = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.PassThrIncNatureLTCGUs112A12_5Per');
        sum = a + b;
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable.Proviso112Applicabledtls.BalanceCG": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var a = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable.' + selfIndex.toString() + '.Proviso112Applicabledtls.FullConsideration');
        var biv = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable.' + selfIndex.toString() + '.Proviso112Applicabledtls.DeductSec48.TotalDedn');
        sum = a - biv;
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable.Proviso112Applicabledtls.CapgainonAssets": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var c = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable.' + selfIndex.toString() + '.Proviso112Applicabledtls.BalanceCG');
        var d = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable.' + selfIndex.toString() + '.Proviso112Applicabledtls.DeductionUs54F');
        if (c < 0) {
          return c;
        } else {
          return Math.max(0, c - d);
        }
      },
"ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable.Proviso112Applicabledtls.DeductSec48.TotalDedn": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable.' + selfIndex.toString() + '.Proviso112Applicabledtls.DeductSec48.AquisitCost') + this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable.' + selfIndex.toString() + '.Proviso112Applicabledtls.DeductSec48.ImproveCost') + this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable.' + selfIndex.toString() + '.Proviso112Applicabledtls.DeductSec48.ExpOnTrans');
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleOfEquityShareUs112A.BalanceCG": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Schedule112A.TotalBalance112A');
        return Math.round(sum);
      },
"ScheduleCGFor23.LongTermCapGain23.SaleOfEquityShareUs112A.CapgainonAssets": elem => {
        var value = 0.0;
        var a = 0.0;
        a = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleOfEquityShareUs112A.BalanceCG');
        var b = 0.0;
        b = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleOfEquityShareUs112A.DeductionUs54F');
        if (a < 0) {
          value = a;
          return value;
        } else {
          value = Math.max(0, a - b);
          return value;
        }
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.BalanceCG": elem => {
        var sum = 0.0;
        var aiii = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.FullConsideration');
        var biv = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.DeductSec48.TotalDedn');
        sum = aiii - biv;
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.CapgainonAssets": elem => {
        var sum = 0.0;
        var bal = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.BalanceCG');
        var ded54f = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.DeductionUs54F');
        if (bal <= 0) {
          return bal;
        } else {
          sum = bal - ded54f;
          return Math.max(sum, 0);
        }
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.DeductSec48.TotalDedn": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.DeductSec48.AquisitCost');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.DeductSec48.ImproveCost');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.DeductSec48.ExpOnTrans');
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.FullConsideration": elem => {
        var sum = 0.0;
        var ic = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.FullValueConsdSec50CA');
        var ii = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.FullValueConsdOthUnqshr');
        sum = ic + ii;
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.FullValueConsdSec50CA": elem => {
        var sum = 0.0;
        var ia = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.FullValueConsdRecvUnqshr');
        var ib = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.FairMrktValueUnqshr');
        sum = Math.max(ia, ib);
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.AquisitCostIndex": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var datePurchase = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.DateofPurchase');
        var dateSale = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.DateofSale');
        var userCost = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.AquisitCost');
        var costInflationPurchase = 1.0;
        var costInflationSale = 1.0;
        if (datePurchase >= "2024-07-23" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
          return sum;
        } else {
          if (datePurchase >= "2001-04-01" && datePurchase <= "2002-03-31") {
            costInflationPurchase = 100;
          } else if (datePurchase >= "2002-04-01" && datePurchase <= "2003-03-31") {
            costInflationPurchase = 105;
          } else if (datePurchase >= "2003-04-01" && datePurchase <= "2004-03-31") {
            costInflationPurchase = 109;
          } else if (datePurchase >= "2004-04-01" && datePurchase <= "2005-03-31") {
            costInflationPurchase = 113;
          } else if (datePurchase >= "2005-04-01" && datePurchase <= "2006-03-31") {
            costInflationPurchase = 117;
          } else if (datePurchase >= "2006-04-01" && datePurchase <= "2007-03-31") {
            costInflationPurchase = 122;
          } else if (datePurchase >= "2007-04-01" && datePurchase <= "2008-03-31") {
            costInflationPurchase = 129;
          } else if (datePurchase >= "2008-04-01" && datePurchase <= "2009-03-31") {
            costInflationPurchase = 137;
          } else if (datePurchase >= "2009-04-01" && datePurchase <= "2010-03-31") {
            costInflationPurchase = 148;
          } else if (datePurchase >= "2010-04-01" && datePurchase <= "2011-03-31") {
            costInflationPurchase = 167;
          } else if (datePurchase >= "2011-04-01" && datePurchase <= "2012-03-31") {
            costInflationPurchase = 184;
          } else if (datePurchase >= "2012-04-01" && datePurchase <= "2013-03-31") {
            costInflationPurchase = 200;
          } else if (datePurchase >= "2013-04-01" && datePurchase <= "2014-03-31") {
            costInflationPurchase = 220;
          } else if (datePurchase >= "2014-04-01" && datePurchase <= "2015-03-31") {
            costInflationPurchase = 240;
          } else if (datePurchase >= "2015-04-01" && datePurchase <= "2016-03-31") {
            costInflationPurchase = 254;
          } else if (datePurchase >= "2016-04-01" && datePurchase <= "2017-03-31") {
            costInflationPurchase = 264;
          } else if (datePurchase >= "2017-04-01" && datePurchase <= "2018-03-31") {
            costInflationPurchase = 272;
          } else if (datePurchase >= "2018-04-01" && datePurchase <= "2019-03-31") {
            costInflationPurchase = 280;
          } else if (datePurchase >= "2019-04-01" && datePurchase <= "2020-03-31") {
            costInflationPurchase = 289;
          } else if (datePurchase >= "2020-04-01" && datePurchase <= "2021-03-31") {
            costInflationPurchase = 301;
          } else if (datePurchase >= "2021-04-01" && datePurchase <= "2022-03-31") {
            costInflationPurchase = 317;
          } else if (datePurchase >= "2022-04-01" && datePurchase <= "2023-03-31") {
            costInflationPurchase = 331;
          } else if (datePurchase >= "2023-04-01" && datePurchase <= "2024-03-31") {
            costInflationPurchase = 348;
          } else if (datePurchase >= "2024-04-01" && datePurchase <= "2025-03-31") {
            costInflationPurchase = 363;
          } else if (datePurchase >= "2025-04-01" && datePurchase <= "2026-03-31") {
            costInflationPurchase = 376;
          }
          if (dateSale >= "2001-04-01" && dateSale <= "2002-03-31") {
            costInflationSale = 100;
          } else if (dateSale >= "2002-04-01" && dateSale <= "2003-03-31") {
            costInflationSale = 105;
          } else if (dateSale >= "2003-04-01" && dateSale <= "2004-03-31") {
            costInflationSale = 109;
          } else if (dateSale >= "2004-04-01" && dateSale <= "2005-03-31") {
            costInflationSale = 113;
          } else if (dateSale >= "2005-04-01" && dateSale <= "2006-03-31") {
            costInflationSale = 117;
          } else if (dateSale >= "2006-04-01" && dateSale <= "2007-03-31") {
            costInflationSale = 122;
          } else if (dateSale >= "2007-04-01" && dateSale <= "2008-03-31") {
            costInflationSale = 129;
          } else if (dateSale >= "2008-04-01" && dateSale <= "2009-03-31") {
            costInflationSale = 137;
          } else if (dateSale >= "2009-04-01" && dateSale <= "2010-03-31") {
            costInflationSale = 148;
          } else if (dateSale >= "2010-04-01" && dateSale <= "2011-03-31") {
            costInflationSale = 167;
          } else if (dateSale >= "2011-04-01" && dateSale <= "2012-03-31") {
            costInflationSale = 184;
          } else if (dateSale >= "2012-04-01" && dateSale <= "2013-03-31") {
            costInflationSale = 200;
          } else if (dateSale >= "2013-04-01" && dateSale <= "2014-03-31") {
            costInflationSale = 220;
          } else if (dateSale >= "2014-04-01" && dateSale <= "2015-03-31") {
            costInflationSale = 240;
          } else if (dateSale >= "2015-04-01" && dateSale <= "2016-03-31") {
            costInflationSale = 254;
          } else if (dateSale >= "2016-04-01" && dateSale <= "2017-03-31") {
            costInflationSale = 264;
          } else if (dateSale >= "2017-04-01" && dateSale <= "2018-03-31") {
            costInflationSale = 272;
          } else if (dateSale >= "2018-04-01" && dateSale <= "2019-03-31") {
            costInflationSale = 280;
          } else if (dateSale >= "2019-04-01" && dateSale <= "2020-03-31") {
            costInflationSale = 289;
          } else if (dateSale >= "2020-04-01" && dateSale <= "2021-03-31") {
            costInflationSale = 301;
          } else if (dateSale >= "2021-04-01" && dateSale <= "2022-03-31") {
            costInflationSale = 317;
          } else if (dateSale >= "2022-04-01" && dateSale <= "2023-03-31") {
            costInflationSale = 331;
          } else if (dateSale >= "2023-04-01" && dateSale <= "2024-03-31") {
            costInflationSale = 348;
          } else if (dateSale >= "2024-04-01" && dateSale <= "2025-03-31") {
            costInflationSale = 363;
          } else if (dateSale >= "2025-04-01" && dateSale <= "2026-03-31") {
            costInflationSale = 376;
          }
          sum = userCost * costInflationSale / costInflationPurchase;
        }
        var out = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
        if (this.jsonService.globalVariables.get("AquisitCostIndexUpdated")) {
          if (out != this.jsonService.globalVariables.get("AquisitCostIndex")) {
            this.jsonService.globalVariables.set("AquisitCostIndexUpdated", false);
            this.jsonService.globalVariables.set("AquisitCostIndex", out);
            return out;
          } else {
            return;
          }
        }
        this.jsonService.globalVariables.set("AquisitCostIndex", out);
        return out;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.Balance": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.FullConsideration50C') - this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.TotalDedn');
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.BalanceForEiB": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" && this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.DateofPurchase') < "2024-07-23") {
          sum = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.FullConsideration50C') - this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.TotalDednForEiB');
          return Math.max(sum, 0);
        } else {
          sum = 0.0;
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.CostOfImprovements.CostOfImprovementsDtls.CostOfImpIndex": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.checkProperty(parentArrayObject, "ImproveDate")) {
          var datePurchase = parentArrayObject.ImproveDate;
        }
        var dateSale = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.DateofSale');
        if (this.jsonService.checkProperty(parentArrayObject, "ImproveCost")) {
          var userCost = parentArrayObject.ImproveCost;
        }
        var costInflationPurchase = 1.0;
        var costInflationSale = 1.0;
        var datePurchaseAcq = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.DateofPurchase');
        if (datePurchaseAcq >= "2024-07-23" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
          return sum;
        } else {
          if (datePurchase == "2001-02") {
            costInflationPurchase = 100;
          } else if (datePurchase == "2002-03") {
            costInflationPurchase = 105;
          } else if (datePurchase == "2003-04") {
            costInflationPurchase = 109;
          } else if (datePurchase == "2004-05") {
            costInflationPurchase = 113;
          } else if (datePurchase == "2005-06") {
            costInflationPurchase = 117;
          } else if (datePurchase == "2006-07") {
            costInflationPurchase = 122;
          } else if (datePurchase == "2007-08") {
            costInflationPurchase = 129;
          } else if (datePurchase == "2008-09") {
            costInflationPurchase = 137;
          } else if (datePurchase == "2009-10") {
            costInflationPurchase = 148;
          } else if (datePurchase == "2010-11") {
            costInflationPurchase = 167;
          } else if (datePurchase == "2011-12") {
            costInflationPurchase = 184;
          } else if (datePurchase == "2012-13") {
            costInflationPurchase = 200;
          } else if (datePurchase == "2013-14") {
            costInflationPurchase = 220;
          } else if (datePurchase == "2014-15") {
            costInflationPurchase = 240;
          } else if (datePurchase == "2015-16") {
            costInflationPurchase = 254;
          } else if (datePurchase == "2016-17") {
            costInflationPurchase = 264;
          } else if (datePurchase == "2017-18") {
            costInflationPurchase = 272;
          } else if (datePurchase == "2018-19") {
            costInflationPurchase = 280;
          } else if (datePurchase == "2019-20") {
            costInflationPurchase = 289;
          } else if (datePurchase == "2020-21") {
            costInflationPurchase = 301;
          } else if (datePurchase == "2021-22") {
            costInflationPurchase = 317;
          } else if (datePurchase == "2022-23") {
            costInflationPurchase = 331;
          } else if (datePurchase == "2023-24") {
            costInflationPurchase = 348;
          } else if (datePurchase == "2024-25") {
            costInflationPurchase = 363;
          } else if (datePurchase == "2025-26") {
            costInflationPurchase = 376;
          }
          if (dateSale >= "2001-04-01" && dateSale <= "2002-03-31") {
            costInflationSale = 100;
          } else if (dateSale >= "2002-04-01" && dateSale <= "2003-03-31") {
            costInflationSale = 105;
          } else if (dateSale >= "2003-04-01" && dateSale <= "2004-03-31") {
            costInflationSale = 109;
          } else if (dateSale >= "2004-04-01" && dateSale <= "2005-03-31") {
            costInflationSale = 113;
          } else if (dateSale >= "2005-04-01" && dateSale <= "2006-03-31") {
            costInflationSale = 117;
          } else if (dateSale >= "2006-04-01" && dateSale <= "2007-03-31") {
            costInflationSale = 122;
          } else if (dateSale >= "2007-04-01" && dateSale <= "2008-03-31") {
            costInflationSale = 129;
          } else if (dateSale >= "2008-04-01" && dateSale <= "2009-03-31") {
            costInflationSale = 137;
          } else if (dateSale >= "2009-04-01" && dateSale <= "2010-03-31") {
            costInflationSale = 148;
          } else if (dateSale >= "2010-04-01" && dateSale <= "2011-03-31") {
            costInflationSale = 167;
          } else if (dateSale >= "2011-04-01" && dateSale <= "2012-03-31") {
            costInflationSale = 184;
          } else if (dateSale >= "2012-04-01" && dateSale <= "2013-03-31") {
            costInflationSale = 200;
          } else if (dateSale >= "2013-04-01" && dateSale <= "2014-03-31") {
            costInflationSale = 220;
          } else if (dateSale >= "2014-04-01" && dateSale <= "2015-03-31") {
            costInflationSale = 240;
          } else if (dateSale >= "2015-04-01" && dateSale <= "2016-03-31") {
            costInflationSale = 254;
          } else if (dateSale >= "2016-04-01" && dateSale <= "2017-03-31") {
            costInflationSale = 264;
          } else if (dateSale >= "2017-04-01" && dateSale <= "2018-03-31") {
            costInflationSale = 272;
          } else if (dateSale >= "2018-04-01" && dateSale <= "2019-03-31") {
            costInflationSale = 280;
          } else if (dateSale >= "2019-04-01" && dateSale <= "2020-03-31") {
            costInflationSale = 289;
          } else if (dateSale >= "2020-04-01" && dateSale <= "2021-03-31") {
            costInflationSale = 301;
          } else if (dateSale >= "2021-04-01" && dateSale <= "2022-03-31") {
            costInflationSale = 317;
          } else if (dateSale >= "2022-04-01" && dateSale <= "2023-03-31") {
            costInflationSale = 331;
          } else if (dateSale >= "2023-04-01" && dateSale <= "2024-03-31") {
            costInflationSale = 348;
          } else if (dateSale >= "2024-04-01" && dateSale <= "2025-03-31") {
            costInflationSale = 363;
          } else if (dateSale >= "2025-04-01" && dateSale <= "2026-03-31") {
            costInflationSale = 376;
          }
          sum = userCost * costInflationSale / costInflationPurchase;
          return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
        }
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.CostOfImprovements.CostOfImprovementsDtls.Slno": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = selfIndexMap[0][1] + 1;
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.CostOfImprovements.TotalImprovecost": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.CostOfImprovements.CostOfImprovementsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "ImproveCost")) {
              sum += arr.ImproveCost;
            }
          }
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.CostOfImprovements.TotalindexImprovecost": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.CostOfImprovements.CostOfImprovementsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "CostOfImpIndex")) {
              sum += arr.CostOfImpIndex;
            }
          }
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.ExcessAmtSec1121a": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI") {
          sum = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.TaxSec1121aiiB') - this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.TaxSec1121a');
          return Math.max(sum, 0);
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.ExemptionOrDednUs54.ExemptionGrandTotal": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.ExemptionOrDednUs54.ExemptionOrDednUs54Dtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "ExemptionAmount")) {
              sum += arr.ExemptionAmount;
            }
          }
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.FullConsideration50C": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.PropertyValuation') <= 1.1 * this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.FullConsideration')) {
          sum = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.FullConsideration');
        } else {
          sum = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.PropertyValuation');
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.LTCGonImmvblPrprty": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sl1c = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.Balance');
        var sl1d = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.ExemptionOrDednUs54.ExemptionGrandTotal');
        var sum = 0.0;
        if (sl1c < 0) {
          sum = sl1c;
        } else {
          sum = Math.max(0, sl1c - sl1d);
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.LTCGonImmvblPrprtyBE": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.DateofPurchase') < "2024-07-23") {
          var sl1c = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.BalanceForEiB');
          var sl1d = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.ExemptionOrDednUs54.ExemptionGrandTotal');
          var sum = 0.0;
          if (sl1c == 0) {
            sum = sl1c;
          } else if (sl1c > 0) {
            sum = Math.max(0, sl1c - sl1d);
          }
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.TaxSec1121a": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI") {
          sum = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.LTCGonImmvblPrprtyBE') * 0.2;
          return Math.max(Math.round(sum), 0);
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.TaxSec1121aiiB": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.DateofPurchase') < "2024-07-23" && this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI") {
          sum = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.LTCGonImmvblPrprty') * 0.125;
          return Math.max(Math.round(sum), 0);
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.TotalDedn": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.AquisitCost');
        var arr = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString());
        var tempArr1 = [];
        if (this.jsonService.checkProperty(arr, "CostOfImprovements")) {
          if (this.jsonService.checkProperty(arr.CostOfImprovements, "CostOfImprovementsDtls")) {
            tempArr1 = arr.CostOfImprovements.CostOfImprovementsDtls;
          }
        }
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            let tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(arr, "CostOfImprovements")) {
              if (this.jsonService.checkProperty(arr.CostOfImprovements, "CostOfImprovementsDtls")) {
                var arr2 = tempElem1;
              }
            }
            if (this.jsonService.checkProperty(arr2, "ImproveCost")) {
              sum += arr2.ImproveCost;
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.ExpOnTrans');
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.TotalDednForEiB": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" && this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.DateofPurchase') < "2024-07-23") {
          sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.AquisitCostIndex');
          sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.CostOfImprovements.TotalindexImprovecost');
          sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.ExpOnTrans');
          return sum;
        } else {
          sum = 0.0;
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.TrnsfImmblPrprty.TrnsfImmblPrprtyDtls.CountryCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (parentArrayObject.StateCode != "99") {
          return "91";
        } else {
          if (elem.value == "91") {
            return "Select";
          }
        }
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.TrnsfImmblPrprty.TrnsfImmblPrprtyDtls.StateCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("state", parentArrayObject.PinCode);
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls.TrnsfImmblPrprty.TrnsfImmblPrprtyDtls.ZipCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (parentArrayObject.StateCode != "99") {
          return "";
        }
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.TotalExcessTax": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "ExcessAmtSec1121a")) {
              sum += tempElem1.ExcessAmtSec1121a;
            }
          }
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.TotalLTCGImmblPrprty": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.SaleofLandBuildDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "LTCGonImmvblPrprty")) {
              sum += tempElem1.LTCGonImmvblPrprty;
            }
          }
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.TotalAmtDeemedLtcg": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.UnutilizedCg.UnutilizedCgPrvYrDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "AmtUnutilized")) {
              sum += tempElem1.AmtUnutilized;
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.AmtDeemedLtcg');
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.TotalAmtNotTaxUsDTAALtcg": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arrayLTCG_11 = tempElem1;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "RES" || arrayLTCG_11.TaxRescertifiedFlag == "Y") {
              if (arrayLTCG_11.ApplicableRate == 0) {
                if (this.jsonService.checkProperty(arrayLTCG_11, "DTAAamt")) {
                  sum += arrayLTCG_11.DTAAamt;
                }
              }
            }
          }
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.TotalAmtTaxUsDTAALtcg": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arrayLTCG_11 = tempElem1;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "RES" || arrayLTCG_11.TaxRescertifiedFlag == "Y") {
              if (arrayLTCG_11.ApplicableRate != 0) {
                if (this.jsonService.checkProperty(arrayLTCG_11, "DTAAamt")) {
                  sum += arrayLTCG_11.DTAAamt;
                }
              }
            }
          }
        }
        return sum;
      },
"ScheduleCGFor23.LongTermCapGain23.TotalLTCG": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.TotalLTCGImmblPrprty');
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Proviso112Applicabledtls")) {
              if (this.jsonService.checkProperty(tempElem1.Proviso112Applicabledtls, "CapgainonAssets")) {
                sum += tempElem1.Proviso112Applicabledtls.CapgainonAssets;
              }
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleOfEquityShareUs112A.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIProvisoSec48.BalanceCG');
        var tempArr2 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            if (this.jsonService.checkProperty(tempElem2, "CapgainonAssets")) {
              sum += tempElem2.CapgainonAssets;
            }
          }
        }
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleOfEquityShareUs112A.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleofForeignAsset.BalonSpeciAsset');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.CapgainonAssets');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.TotalAmtDeemedLtcg');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.PassThrIncNatureLTCG');
        sum -= this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.TotalAmtNotTaxUsDTAALtcg');
        sum += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.CapitalLossBuyBackShares.TotalCapitalLossBuyBackShares');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.CapitalLossBuyBackShares.TotalCapitalLossBuyBackShares": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.CapitalLossBuyBackShares.CapitalLossBuyBackSharesDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "Amount")) {
              sum += arr.Amount;
            }
          }
        }
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT.EquityMFonSTTDtls.BalanceCG": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var a = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT.' + selfIndex.toString() + '.EquityMFonSTTDtls.FullConsideration');
        var biv = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT.' + selfIndex.toString() + '.EquityMFonSTTDtls.DeductSec48.TotalDedn');
        sum = a - biv;
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT.EquityMFonSTTDtls.CapgainonAssets": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT.' + selfIndex.toString() + '.EquityMFonSTTDtls.BalanceCG') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT.' + selfIndex.toString() + '.EquityMFonSTTDtls.LossSec94of7Or94of8');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT.EquityMFonSTTDtls.DeductSec48.TotalDedn": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT.' + selfIndex.toString() + '.EquityMFonSTTDtls.DeductSec48.AquisitCost') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT.' + selfIndex.toString() + '.EquityMFonSTTDtls.DeductSec48.ImproveCost') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT.' + selfIndex.toString() + '.EquityMFonSTTDtls.DeductSec48.ExpOnTrans');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls.ApplicableRate": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls.' + selfIndex.toString() + '.TaxRescertifiedFlag') == "Y" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "RES" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NOR") {
          sum = Math.min(this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls.' + selfIndex.toString() + '.RateAsPerTreaty'), this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls.' + selfIndex.toString() + '.RateAsPerITAct'));
        }
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.BalanceCG": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI" || this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y") {
          sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.FullConsideration') - this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.DeductSec48.TotalDedn');
        }
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.CapgainonAssets": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI" || this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "Y") {
          sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.BalanceCG') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.LossSec94of7Or94of8');
        }
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.DeductSec48.TotalDedn": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.DeductSec48.AquisitCost') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.DeductSec48.ImproveCost') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.DeductSec48.ExpOnTrans');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.FullConsideration": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.FullValueConsdSec50CA') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.FullValueConsdOthUnqshr');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.FullValueConsdSec50CA": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.FullValueConsdRecvUnqshr'), this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.FairMrktValueUnqshr'));
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.NRITransacSec48Dtl.NRItaxSTTNotPaid": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" && this.jsonService.getData('PartA_GEN1.FilingStatus.BenefitUs115HFlg') == "N") {
          return sum;
        }
      },
"ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCG": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCG20Per') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCG30Per') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCGAppRate');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.BalanceCG": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.FullConsideration') - this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.DeductSec48.TotalDedn');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.CapgainonAssets": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.BalanceCG') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.LossSec94of7Or94of8');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.DeductSec48.TotalDedn": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.DeductSec48.AquisitCost') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.DeductSec48.ImproveCost') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.DeductSec48.ExpOnTrans');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.FullConsideration": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.FullValueConsdOthUnqshr') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.FullValueConsdSec50CA');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.FullValueConsdSec50CA": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.FullValueConsdRecvUnqshr'), this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.FairMrktValueUnqshr'));
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.Balance": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.FullConsideration50C') - this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.TotalDedn');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.FullConsideration50C": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.PropertyValuation') <= 1.1 * this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.FullConsideration')) {
          sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.FullConsideration');
        } else {
          sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.PropertyValuation');
        }
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.STCGonImmvblPrprty": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sl1c = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.Balance');
        var sl1d = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.DeductionUs54B');
        var sum = 0.0;
        if (sl1c < 0) {
          sum = sl1c;
        } else {
          sum = Math.max(0, sl1c - sl1d);
        }
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.TotalDedn": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.AquisitCost') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.ImproveCost') + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.' + selfIndex.toString() + '.ExpOnTrans');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.TrnsfImmblPrprty.TrnsfImmblPrprtyDtls.CountryCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (parentArrayObject.StateCode != "99") {
          return "91";
        }
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.TrnsfImmblPrprty.TrnsfImmblPrprtyDtls.StateCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("state", parentArrayObject.PinCode);
      },
"ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls.TrnsfImmblPrprty.TrnsfImmblPrprtyDtls.ZipCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (parentArrayObject.StateCode != "99") {
          return "";
        }
      },
"ScheduleCGFor23.ShortTermCapGainFor23.TotalAmtDeemedStcg": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.UnutilizedCg.UnutilizedCgPrvYrDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "AmtUnutilized")) {
              sum += tempElem1.AmtUnutilized;
            }
          }
        }
        sum = sum + this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.AmtDeemedStcg');
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.TotalAmtNotTaxUsDTAAStcg": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arraySTCG_8 = tempElem1;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "RES" || arraySTCG_8.TaxRescertifiedFlag == "Y") {
              if (arraySTCG_8.ApplicableRate == 0) {
                if (this.jsonService.checkProperty(arraySTCG_8, "DTAAamt")) {
                  sum += arraySTCG_8.DTAAamt;
                }
              }
            }
          }
        }
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.TotalAmtTaxUsDTAAStcg": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arraySTCG_8 = tempElem1;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "RES" || arraySTCG_8.TaxRescertifiedFlag == "Y") {
              if (arraySTCG_8.ApplicableRate != 0) {
                if (this.jsonService.checkProperty(arraySTCG_8, "DTAAamt")) {
                  sum += arraySTCG_8.DTAAamt;
                }
              }
            }
          }
        }
        return sum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.TotalSTCG": elem => {
        var totalSum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleofLandBuild.SaleofLandBuildDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "STCGonImmvblPrprty")) {
              totalSum += tempElem1.STCGonImmvblPrprty;
            }
          }
        }
        var tempArr2 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            if (this.jsonService.checkProperty(tempElem2, "EquityMFonSTTDtls")) {
              if (this.jsonService.checkProperty(tempElem2.EquityMFonSTTDtls, "CapgainonAssets")) {
                totalSum += tempElem2.EquityMFonSTTDtls.CapgainonAssets;
              }
            }
          }
        }
        totalSum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRITransacSec48Dtl.NRItaxSTTPaid');
        totalSum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRITransacSec48Dtl.NRItaxSTTNotPaid');
        totalSum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRISecur115AD.CapgainonAssets');
        totalSum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.SaleOnOtherAssets.CapgainonAssets');
        totalSum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.TotalAmtDeemedStcg');
        totalSum += this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCG');
        totalSum -= this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.TotalAmtNotTaxUsDTAAStcg');
        var tempArr3 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.CapitalLossBuyBackShares.CapitalLossBuyBackSharesDtls');
        if (tempArr3 != undefined) {
          for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
            var tempElem3 = tempArr3[itQ3];
            if (this.jsonService.checkProperty(tempElem3, "Amount")) {
              totalSum += tempElem3.Amount;
            }
          }
        }
        return totalSum;
      },
"ScheduleCGFor23.ShortTermCapGainFor23.UnutilizedCg.UnutilizedCgPrvYrDtls.SectionClmd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.UnutilizedCg.UnutilizedCgPrvYrDtls.' + selfIndex.toString() + '.PrvYrInWhichAsstTrnsfrd') != "") {
          return "54B";
        }
      },
"ScheduleCGFor23.SumOfCGIncm": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYrCapGain');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYrCapGain');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYrCapGain');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYrCapGain');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYrCapGain');
        sum += this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYrCapGain');
        return sum;
      },
"ScheduleCGFor23.TotScheduleCGFor23": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCGFor23.IncmFromVDATrnsf') + this.jsonService.getData('ScheduleCGFor23.SumOfCGIncm');
        return sum;
      },
"ScheduleCYLA.HP.IncCYLA.IncOfCurYrAfterSetOff": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCYLA.HP.IncCYLA.IncOfCurYrUnderThatHead') - this.jsonService.getData('ScheduleCYLA.HP.IncCYLA.OthSrcLossNoRaceHorseSetoff'), 0);
        return sum;
      },
"ScheduleCYLA.HP.IncCYLA.IncOfCurYrUnderThatHead": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleHP.TotalIncomeChargeableUnHP'));
        return sum;
      },
"ScheduleCYLA.HP.IncCYLA.OthSrcLossNoRaceHorseSetoff": elem => {
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var hpos = 0.0;
          var osloss = 0.0;
          var hpinc = 0.0;
          osloss = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse'));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff');
          osloss = Math.max(0, osloss - adjtdremloss);
          hpinc = this.jsonService.getData('ScheduleCYLA.HP.IncCYLA.IncOfCurYrUnderThatHead');
          hpos = Math.min(hpinc, osloss);
          return hpos;
        }
      },
"ScheduleCYLA.IncOSDTAA.IncCYLA.HPlossCurYrSetoff": elem => {
        var Osdtaahp = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return Osdtaahp;
        }
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var Osdtaaos = 0.0;
          var hploss = 0.0;
          var Osdtaainc = 0.0;
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.HPlossCurYrSetoff');
          hploss = Math.max(0, Math.min(this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotHPlossCurYr'), 200000));
          hploss = Math.max(0, hploss - adjtdremloss);
          Osdtaainc = this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.IncOfCurYrUnderThatHead');
          Osdtaaos = Math.max(0, this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff'));
          Osdtaahp = Math.max(0, Osdtaainc - Osdtaaos);
          // fmt.Println("\n dpk11fifteenhp 13s  :",Osdtaahp)
          Osdtaahp = Math.min(Osdtaahp, hploss);
          return Osdtaahp;
        }
      },
"ScheduleCYLA.IncOSDTAA.IncCYLA.IncOfCurYrAfterSetOff": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.IncOfCurYrUnderThatHead') - this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.HPlossCurYrSetoff') - this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff'), 0);
        return sum;
      },
"ScheduleCYLA.IncOSDTAA.IncCYLA.IncOfCurYrUnderThatHead": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.TotalAmtTaxUsDTAASchOs'));
        return sum;
      },
"ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff": elem => {
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var Osdtaaos = 0.0;
          var osloss = 0.0;
          var Osdtaainc = 0.0;
          osloss = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse'));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff');
          osloss = Math.max(0, osloss - adjtdremloss);
          Osdtaainc = this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.IncOfCurYrUnderThatHead');
          Osdtaaos = Math.min(Osdtaainc, osloss);
          return Osdtaaos;
        }
      },
"ScheduleCYLA.LTCG12_5Per.IncCYLA.HPlossCurYrSetoff": elem => {
        var twelvefivephp = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return twelvefivephp;
        }
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var twelvefivepos = 0.0;
          var hploss = 0.0;
          var twelvefivepinc = 0.0;
          hploss = Math.max(0, Math.min(this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotHPlossCurYr'), 200000));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.HPlossCurYrSetoff');
          hploss = Math.max(0, hploss - adjtdremloss);
          twelvefivepinc = this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.IncOfCurYrUnderThatHead');
          twelvefivepos = Math.max(0, this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.OthSrcLossNoRaceHorseSetoff'));
          twelvefivephp = Math.max(0, twelvefivepinc - twelvefivepos - 0);
          twelvefivephp = Math.min(twelvefivephp, hploss);
          return twelvefivephp;
        }
      },
"ScheduleCYLA.LTCG12_5Per.IncCYLA.IncOfCurYrAfterSetOff": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.IncOfCurYrUnderThatHead') - this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.HPlossCurYrSetoff') - this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.OthSrcLossNoRaceHorseSetoff'), 0);
        return sum;
      },
"ScheduleCYLA.LTCG12_5Per.IncCYLA.IncOfCurYrUnderThatHead": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcg12_5Per.CurrYrCapGain'));
        return sum;
      },
"ScheduleCYLA.LTCG12_5Per.IncCYLA.OthSrcLossNoRaceHorseSetoff": elem => {
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var twelvefiveos = 0.0;
          var osloss = 0.0;
          var twelvefiveinc = 0.0;
          osloss = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse'));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.HP.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff');
          osloss = Math.max(0, osloss - adjtdremloss);
          twelvefiveinc = this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.IncOfCurYrUnderThatHead');
          twelvefiveos = Math.min(twelvefiveinc, osloss);
          return twelvefiveos;
        }
      },
"ScheduleCYLA.LTCGDTAARate.IncCYLA.HPlossCurYrSetoff": elem => {
        var ltcgdtaahp = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return ltcgdtaahp;
        }
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var ltcgdtaaos = 0.0;
          var hploss = 0.0;
          var ltcgdtaainc = 0.0;
          hploss = Math.max(0, Math.min(this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotHPlossCurYr'), 200000));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCGDTAARate.IncCYLA.HPlossCurYrSetoff');
          hploss = Math.max(0, hploss - adjtdremloss);
          ltcgdtaainc = this.jsonService.getData('ScheduleCYLA.LTCGDTAARate.IncCYLA.IncOfCurYrUnderThatHead');
          ltcgdtaaos = Math.max(0, this.jsonService.getData('ScheduleCYLA.LTCGDTAARate.IncCYLA.OthSrcLossNoRaceHorseSetoff'));
          ltcgdtaahp = Math.max(0, ltcgdtaainc - ltcgdtaaos - 0);
          ltcgdtaahp = Math.min(ltcgdtaahp, hploss);
          return ltcgdtaahp;
        }
      },
"ScheduleCYLA.LTCGDTAARate.IncCYLA.IncOfCurYrAfterSetOff": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCYLA.LTCGDTAARate.IncCYLA.IncOfCurYrUnderThatHead') - this.jsonService.getData('ScheduleCYLA.LTCGDTAARate.IncCYLA.HPlossCurYrSetoff') - this.jsonService.getData('ScheduleCYLA.LTCGDTAARate.IncCYLA.OthSrcLossNoRaceHorseSetoff'), 0);
        return sum;
      },
"ScheduleCYLA.LTCGDTAARate.IncCYLA.IncOfCurYrUnderThatHead": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InLtcgDTAARate.CurrYrCapGain'));
        return sum;
      },
"ScheduleCYLA.LTCGDTAARate.IncCYLA.OthSrcLossNoRaceHorseSetoff": elem => {
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var ltcgdtaaos = 0.0;
          var osloss = 0.0;
          var ltcgdtaainc = 0.0;
          osloss = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse'));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.HP.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCGDTAARate.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff');
          osloss = Math.max(0, osloss - adjtdremloss);
          ltcgdtaainc = this.jsonService.getData('ScheduleCYLA.LTCGDTAARate.IncCYLA.IncOfCurYrUnderThatHead');
          ltcgdtaaos = Math.min(ltcgdtaainc, osloss);
          return ltcgdtaaos;
        }
      },
"ScheduleCYLA.LossRemAftSetOff.BalHPlossCurYrAftSetoff": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          var currentloss = this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotHPlossCurYr');
          var setoffloss = this.jsonService.getData('ScheduleCYLA.TotalLossSetOff.TotHPlossCurYrSetoff');
          return Math.max(0, currentloss - setoffloss);
        }
      },
"ScheduleCYLA.LossRemAftSetOff.BalOthSrcLossNoRaceHorseAftSetoff": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse') - this.jsonService.getData('ScheduleCYLA.TotalLossSetOff.TotOthSrcLossNoRaceHorseSetoff'));
        return sum;
      },
"ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.HPlossCurYrSetoff": elem => {
        var noracehorsehp = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return noracehorsehp;
        }
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var noracehorseos = 0.0;
          var hploss = 0.0;
          var noracehorseinc = 0.0;
          hploss = Math.max(0, Math.min(this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotHPlossCurYr'), 200000));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff');
          hploss = Math.max(0, hploss - adjtdremloss);
          noracehorseinc = this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.IncOfCurYrUnderThatHead');
          noracehorseos = Math.max(0, 0);
          noracehorsehp = Math.max(0, noracehorseinc - noracehorseos);
          noracehorsehp = Math.min(noracehorsehp, hploss);
          return noracehorsehp;
        }
      },
"ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.IncOfCurYrAfterSetOff": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.IncOfCurYrUnderThatHead') - this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.HPlossCurYrSetoff'), 0);
        return sum;
      },
"ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.IncOfCurYrUnderThatHead": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.BalanceNoRaceHorse'));
        return sum;
      },
"ScheduleCYLA.OthSrcRaceHorse.IncCYLA.HPlossCurYrSetoff": elem => {
        var racehorsehp = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return racehorsehp;
        }
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var racehorseos = 0.0;
          var hploss = 0.0;
          var racehorseinc = 0.0;
          hploss = Math.max(0, Math.min(this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotHPlossCurYr'), 200000));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.HPlossCurYrSetoff');
          hploss = Math.max(0, hploss - adjtdremloss);
          racehorseinc = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.IncOfCurYrUnderThatHead');
          racehorseos = Math.max(0, this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff'));
          racehorsehp = Math.max(0, racehorseinc - racehorseos - 0);
          racehorsehp = Math.min(racehorsehp, hploss);
          return racehorsehp;
        }
      },
"ScheduleCYLA.OthSrcRaceHorse.IncCYLA.IncOfCurYrAfterSetOff": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.IncOfCurYrUnderThatHead') - this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.HPlossCurYrSetoff') - this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff'), 0);
        return sum;
      },
"ScheduleCYLA.OthSrcRaceHorse.IncCYLA.IncOfCurYrUnderThatHead": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleOS.IncFromOwnHorse.BalanceOwnRaceHorse'));
        return sum;
      },
"ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff": elem => {
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var Osdtaaos = 0.0;
          var osloss = 0.0;
          var Osdtaainc = 0.0;
          osloss = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse'));
          var adjtdremloss = 0.0;
          osloss = Math.max(0, osloss);
          Osdtaainc = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.IncOfCurYrUnderThatHead');
          Osdtaaos = Math.min(Osdtaainc, osloss);
          return Osdtaaos;
        }
      },
"ScheduleCYLA.STCG20Per.IncCYLA.HPlossCurYrSetoff": elem => {
        var twentyhp = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return twentyhp;
        }
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var twentyos = 0.0;
          var hploss = 0.0;
          var twentyinc = 0.0;
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.HPlossCurYrSetoff');
          hploss = Math.max(0, Math.min(this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotHPlossCurYr'), 200000));
          hploss = Math.max(0, hploss - adjtdremloss);
          twentyinc = this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.IncOfCurYrUnderThatHead');
          twentyos = Math.max(0, this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.OthSrcLossNoRaceHorseSetoff'));
          twentyhp = Math.max(0, twentyinc - twentyos);
          // fmt.Println("\n dpk11fifteenhp 13s  :",twentyhp)
          twentyhp = Math.min(twentyhp, hploss);
          return twentyhp;
        }
      },
"ScheduleCYLA.STCG20Per.IncCYLA.IncOfCurYrAfterSetOff": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.IncOfCurYrUnderThatHead') - this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.HPlossCurYrSetoff') - this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.OthSrcLossNoRaceHorseSetoff'), 0);
        return sum;
      },
"ScheduleCYLA.STCG20Per.IncCYLA.IncOfCurYrUnderThatHead": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg20Per.CurrYrCapGain'));
        return sum;
      },
"ScheduleCYLA.STCG20Per.IncCYLA.OthSrcLossNoRaceHorseSetoff": elem => {
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var twentyos = 0.0;
          var osloss = 0.0;
          var twentyinc = 0.0;
          osloss = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse'));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.HP.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff');
          osloss = Math.max(0, osloss - adjtdremloss);
          twentyinc = this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.IncOfCurYrUnderThatHead');
          twentyos = Math.min(twentyinc, osloss);
          return twentyos;
        }
      },
"ScheduleCYLA.STCG30Per.IncCYLA.HPlossCurYrSetoff": elem => {
        var thirtyhp = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return thirtyhp;
        }
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var thirtyos = 0.0;
          var hploss = 0.0;
          var thirtyinc = 0.0;
          hploss = Math.max(0, Math.min(this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotHPlossCurYr'), 200000));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.HPlossCurYrSetoff');
          hploss = Math.max(0, hploss - adjtdremloss);
          thirtyinc = this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.IncOfCurYrUnderThatHead');
          thirtyos = Math.max(0, this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.OthSrcLossNoRaceHorseSetoff'));
          thirtyhp = Math.max(0, thirtyinc - thirtyos);
          thirtyhp = Math.min(thirtyhp, hploss);
          return thirtyhp;
        }
      },
"ScheduleCYLA.STCG30Per.IncCYLA.IncOfCurYrAfterSetOff": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.IncOfCurYrUnderThatHead') - this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.HPlossCurYrSetoff') - this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.OthSrcLossNoRaceHorseSetoff'), 0);
        return sum;
      },
"ScheduleCYLA.STCG30Per.IncCYLA.IncOfCurYrUnderThatHead": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcg30Per.CurrYrCapGain'));
        return sum;
      },
"ScheduleCYLA.STCG30Per.IncCYLA.OthSrcLossNoRaceHorseSetoff": elem => {
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var thityos = 0.0;
          var osloss = 0.0;
          var thityinc = 0.0;
          osloss = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse'));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.HP.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff');
          osloss = Math.max(0, osloss - adjtdremloss);
          thityinc = this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.IncOfCurYrUnderThatHead');
          thityos = Math.min(thityinc, osloss);
          return thityos;
        }
      },
"ScheduleCYLA.STCGAppRate.IncCYLA.HPlossCurYrSetoff": elem => {
        var apprthp = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return apprthp;
        }
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var apprtos = 0.0;
          var hploss = 0.0;
          var apprtinc = 0.0;
          hploss = Math.max(0, Math.min(this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotHPlossCurYr'), 200000));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.HPlossCurYrSetoff');
          hploss = Math.max(0, hploss - adjtdremloss);
          apprtinc = this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.IncOfCurYrUnderThatHead');
          apprtos = Math.max(0, this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.OthSrcLossNoRaceHorseSetoff'));
          apprthp = Math.max(0, apprtinc - apprtos - 0);
          apprthp = Math.min(apprthp, hploss);
          return apprthp;
        }
      },
"ScheduleCYLA.STCGAppRate.IncCYLA.IncOfCurYrAfterSetOff": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.IncOfCurYrUnderThatHead') - this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.HPlossCurYrSetoff') - this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.OthSrcLossNoRaceHorseSetoff'), 0);
        return sum;
      },
"ScheduleCYLA.STCGAppRate.IncCYLA.IncOfCurYrUnderThatHead": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgAppRate.CurrYrCapGain'));
        return sum;
      },
"ScheduleCYLA.STCGAppRate.IncCYLA.OthSrcLossNoRaceHorseSetoff": elem => {
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var apprtos = 0.0;
          var osloss = 0.0;
          var apprtinc = 0.0;
          osloss = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse'));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.HP.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff');
          osloss = Math.max(0, osloss - adjtdremloss);
          apprtinc = this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.IncOfCurYrUnderThatHead');
          apprtos = Math.min(apprtinc, osloss);
          return apprtos;
        }
      },
"ScheduleCYLA.STCGDTAARate.IncCYLA.HPlossCurYrSetoff": elem => {
        var stcgdtaahp = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return stcgdtaahp;
        }
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var stcgdtaaos = 0.0;
          var hploss = 0.0;
          var stcgdtaainc = 0.0;
          hploss = Math.max(0, Math.min(this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotHPlossCurYr'), 200000));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.HPlossCurYrSetoff');
          hploss = Math.max(0, hploss - adjtdremloss);
          stcgdtaainc = this.jsonService.getData('ScheduleCYLA.STCGDTAARate.IncCYLA.IncOfCurYrUnderThatHead');
          stcgdtaaos = Math.max(0, this.jsonService.getData('ScheduleCYLA.STCGDTAARate.IncCYLA.OthSrcLossNoRaceHorseSetoff'));
          stcgdtaahp = Math.max(0, stcgdtaainc - stcgdtaaos - 0);
          stcgdtaahp = Math.min(stcgdtaahp, hploss);
          return stcgdtaahp;
        }
      },
"ScheduleCYLA.STCGDTAARate.IncCYLA.IncOfCurYrAfterSetOff": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCYLA.STCGDTAARate.IncCYLA.IncOfCurYrUnderThatHead') - this.jsonService.getData('ScheduleCYLA.STCGDTAARate.IncCYLA.HPlossCurYrSetoff') - this.jsonService.getData('ScheduleCYLA.STCGDTAARate.IncCYLA.OthSrcLossNoRaceHorseSetoff'), 0);
        return sum;
      },
"ScheduleCYLA.STCGDTAARate.IncCYLA.IncOfCurYrUnderThatHead": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleCGFor23.CurrYrLosses.InStcgDTAARate.CurrYrCapGain'));
        return sum;
      },
"ScheduleCYLA.STCGDTAARate.IncCYLA.OthSrcLossNoRaceHorseSetoff": elem => {
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var stcgdtaaos = 0.0;
          var osloss = 0.0;
          var stcgdtaainc = 0.0;
          osloss = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse'));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.HP.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.OthSrcLossNoRaceHorseSetoff');
          osloss = Math.max(0, osloss - adjtdremloss);
          stcgdtaainc = this.jsonService.getData('ScheduleCYLA.STCGDTAARate.IncCYLA.IncOfCurYrUnderThatHead');
          stcgdtaaos = Math.min(stcgdtaainc, osloss);
          return stcgdtaaos;
        }
      },
"ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff": elem => {
        var salhp = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return salhp;
        }
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var salos = 0.0;
          var hploss = 0.0;
          var salinc = 0.0;
          hploss = Math.max(0, Math.min(this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotHPlossCurYr'), 200000));
          var adjtdremloss = 0.0;
          hploss = Math.max(0, hploss - adjtdremloss);
          salinc = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.IncOfCurYrUnderThatHead');
          salos = Math.max(0, this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.OthSrcLossNoRaceHorseSetoff'));
          salhp = Math.max(0, salinc - salos - 0);
          salhp = Math.min(salhp, hploss);
          return salhp;
        }
      },
"ScheduleCYLA.Salary.IncCYLA.IncOfCurYrAfterSetOff": elem => {
        var sum = 0.0;
        sum = Math.max(this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.IncOfCurYrUnderThatHead') - this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff') - this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.OthSrcLossNoRaceHorseSetoff'), 0);
        return sum;
      },
"ScheduleCYLA.Salary.IncCYLA.IncOfCurYrUnderThatHead": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleS.TotIncUnderHeadSalaries');
        return sum;
      },
"ScheduleCYLA.Salary.IncCYLA.OthSrcLossNoRaceHorseSetoff": elem => {
        if (this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "N" || this.jsonService.getData('ScheduleCYLA.EditAutopoulatedDetail') == "") {
          var salos = 0.0;
          var osloss = 0.0;
          var salinc = 0.0;
          osloss = Math.max(0, this.jsonService.getData('ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse'));
          var adjtdremloss = this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff');
          osloss = Math.max(0, osloss - adjtdremloss);
          salinc = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.IncOfCurYrUnderThatHead');
          salos = Math.min(salinc, osloss);
          return salos;
        }
      },
"ScheduleCYLA.TotalCurYr.TotHPlossCurYr": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleHP.TotalIncomeChargeableUnHP') < 0) {
          sum = this.jsonService.getData('ScheduleHP.TotalIncomeChargeableUnHP') * -1.0;
        }
        return sum;
      },
"ScheduleCYLA.TotalCurYr.TotOthSrcLossNoRaceHorse": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.BalanceNoRaceHorse') < 0) {
          sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.BalanceNoRaceHorse') * -1.0;
        }
        return sum;
      },
"ScheduleCYLA.TotalLossSetOff.TotHPlossCurYrSetoff": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.STCGDTAARate.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.LTCGDTAARate.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcExclRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.HPlossCurYrSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.HPlossCurYrSetoff');
          return sum;
        }
      },
"ScheduleCYLA.TotalLossSetOff.TotOthSrcLossNoRaceHorseSetoff": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleCYLA.Salary.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.HP.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCG30Per.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCGAppRate.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCGDTAARate.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.LTCGDTAARate.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.OthSrcRaceHorse.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.IncOSDTAA.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.STCG20Per.IncCYLA.OthSrcLossNoRaceHorseSetoff') + this.jsonService.getData('ScheduleCYLA.LTCG12_5Per.IncCYLA.OthSrcLossNoRaceHorseSetoff');
        return sum;
      },
"ScheduleEI.IncNotChrgblAsPerDTAA.IncNotChrgblAsPerDTAADtls.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var country = "";
        country = this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleEI.IncNotChrgblAsPerDTAA.IncNotChrgblAsPerDTAADtls.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
        return country;
      },
"ScheduleEI.IncNotChrgblToTax": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleEI.IncNotChrgblAsPerDTAA.IncNotChrgblAsPerDTAADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "AmountOfIncome")) {
              sum += tempElem1.AmountOfIncome;
            }
          }
        }
        return sum;
      },
"ScheduleEI.NetAgriIncOrOthrIncRule7": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleEI.GrossAgriRecpt') - this.jsonService.getData('ScheduleEI.ExpIncAgri') - this.jsonService.getData('ScheduleEI.UnabAgriLossPrev8'));
        return sum;
      },
"ScheduleEI.Others": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleEI.OthersInc.OthersIncDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "OthAmount")) {
              sum += tempElem1.OthAmount;
            }
          }
        }
        return sum;
      },
"ScheduleEI.PassThrIncNotChrgblTax": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('SchedulePTI.SchedulePTIDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var elem = tempElem1;
            if (this.jsonService.checkProperty(elem, "IncClmdPTI")) {
              if (this.jsonService.checkProperty(elem.IncClmdPTI, "Sec23FBB")) {
                if (this.jsonService.checkProperty(elem.IncClmdPTI.Sec23FBB, "NetIncomeLoss")) {
                  sum += elem.IncClmdPTI.Sec23FBB.NetIncomeLoss;
                }
              }
            }
            if (this.jsonService.checkProperty(elem, "IncClmdPTI")) {
              if (this.jsonService.checkProperty(elem.IncClmdPTI, "SecBIncExmptDtl")) {
                if (this.jsonService.checkProperty(elem.IncClmdPTI.SecBIncExmptDtl, "SecBCIncExmptDtl")) {
                  if (this.jsonService.checkProperty(elem.IncClmdPTI.SecBIncExmptDtl.SecBCIncExmptDtl, "NetIncomeLoss")) {
                    sum += elem.IncClmdPTI.SecBIncExmptDtl.SecBCIncExmptDtl.NetIncomeLoss;
                  }
                }
              }
            }
            if (this.jsonService.checkProperty(elem, "IncClmdPTI")) {
              if (this.jsonService.checkProperty(elem.IncClmdPTI, "SecCIncExmptDtl")) {
                if (this.jsonService.checkProperty(elem.IncClmdPTI.SecCIncExmptDtl, "SecBCIncExmptDtl")) {
                  if (this.jsonService.checkProperty(elem.IncClmdPTI.SecCIncExmptDtl.SecBCIncExmptDtl, "NetIncomeLoss")) {
                    sum += elem.IncClmdPTI.SecCIncExmptDtl.SecBCIncExmptDtl.NetIncomeLoss;
                  }
                }
              }
            }
          }
        }
        return sum;
      },
"ScheduleEI.TotalExemptInc": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleEI.InterestInc');
        sum += this.jsonService.getData('ScheduleEI.NetAgriIncOrOthrIncRule7');
        sum += this.jsonService.getData('ScheduleEI.Others');
        sum += this.jsonService.getData('ScheduleEI.IncNotChrgblToTax');
        sum += this.jsonService.getData('ScheduleEI.PassThrIncNotChrgblTax');
        return sum;
      },
"ScheduleESOP.ScheduleESOP2122_Type.AssessmentYear": elem => {
        if (this.jsonService.getData('ScheduleESOP.PanofStartUp') != "" && this.jsonService.getData('ScheduleESOP.DPIITRegNo') != "") {
          return "2021-22";
        }
      },
"ScheduleESOP.ScheduleESOP2122_Type.BalanceTaxCF": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleESOP.ScheduleESOP2122_Type.TaxDeferredBFEarlierAY') - this.jsonService.getData('ScheduleESOP.ScheduleESOP2122_Type.TaxPayableCurrentAY'));
        return sum;
      },
"ScheduleESOP.ScheduleESOP2122_Type.ScheduleESOPEventDtls.DateOfCeasing": elem => {
        if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2122_Type.ScheduleESOPEventDtls.CeasedEmployee') == "Y") {} else {
          return "";
        }
      },
"ScheduleESOP.ScheduleESOP2122_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType.TaxAttributedAmt": elem => {
        var sum = 0.0;
        var stype = "";
        stype = this.jsonService.getData('ScheduleESOP.ScheduleESOP2122_Type.ScheduleESOPEventDtls.SecurityType');
        var ceased = "";
        ceased = this.jsonService.getData('ScheduleESOP.ScheduleESOP2122_Type.ScheduleESOPEventDtls.CeasedEmployee');
        var amt = 0;
        amt = this.jsonService.getData('ScheduleESOP.ScheduleESOP2122_Type.TaxDeferredBFEarlierAY');
        if (stype == "FS" || stype == "PS" && ceased == "Y") {
          return amt;
        }
      },
"ScheduleESOP.ScheduleESOP2122_Type.TaxPayableCurrentAY": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleESOP.ScheduleESOP2122_Type.TaxDeferredBFEarlierAY');
        return sum;
      },
"ScheduleESOP.ScheduleESOP2122_Type.TotalTaxAttributedAmt21": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleESOP.ScheduleESOP2122_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TaxAttributedAmt")) {
              sum += tempElem1.TaxAttributedAmt;
            }
          }
        }
        return sum;
      },
"ScheduleESOP.ScheduleESOP2223_Type.AssessmentYear": elem => {
        if (this.jsonService.getData('ScheduleESOP.PanofStartUp') != "" && this.jsonService.getData('ScheduleESOP.DPIITRegNo') != "") {
          return "2022-23";
        }
      },
"ScheduleESOP.ScheduleESOP2223_Type.BalanceTaxCF": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.TaxDeferredBFEarlierAY') - this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.TaxPayableCurrentAY'));
        return sum;
      },
"ScheduleESOP.ScheduleESOP2223_Type.ScheduleESOPEventDtls.DateOfCeasing": elem => {
        if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.ScheduleESOPEventDtls.CeasedEmployee') == "Y") {} else {
          return "";
        }
      },
"ScheduleESOP.ScheduleESOP2223_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType.TaxAttributedAmt": elem => {
        var sum = 0.0;
        var stype = "";
        stype = this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.ScheduleESOPEventDtls.SecurityType');
        var ceased = "";
        ceased = this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.ScheduleESOPEventDtls.CeasedEmployee');
        var amt = 0;
        amt = this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.TaxDeferredBFEarlierAY');
        if (stype == "FS" || stype == "PS" && ceased == "Y") {
          return amt;
        }
      },
"ScheduleESOP.ScheduleESOP2223_Type.TaxPayableCurrentAY": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.ScheduleESOPEventDtls.CeasedEmployee') == "Y" || this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.ScheduleESOPEventDtls.SecurityType') == "FS") {
          sum = this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.TaxDeferredBFEarlierAY');
        } else if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.ScheduleESOPEventDtls.CeasedEmployee') == "N") {
          if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.ScheduleESOPEventDtls.SecurityType') == "PS") {
            var tempArr1 = this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType');
            if (tempArr1 != undefined) {
              for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
                var tempElem1 = tempArr1[itQ1];
                var arr = tempElem1;
                if (this.jsonService.checkProperty(arr, "TaxAttributedAmt")) {
                  sum += arr.TaxAttributedAmt;
                }
              }
            }
          }
        }
        return sum;
      },
"ScheduleESOP.ScheduleESOP2223_Type.TotalTaxAttributedAmt22": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleESOP.ScheduleESOP2223_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TaxAttributedAmt")) {
              sum += tempElem1.TaxAttributedAmt;
            }
          }
        }
        return sum;
      },
"ScheduleESOP.ScheduleESOP2324_Type.AssessmentYear": elem => {
        if (this.jsonService.getData('ScheduleESOP.PanofStartUp') != "" && this.jsonService.getData('ScheduleESOP.DPIITRegNo') != "") {
          return "2023-24";
        }
      },
"ScheduleESOP.ScheduleESOP2324_Type.BalanceTaxCF": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.TaxDeferredBFEarlierAY') - this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.TaxPayableCurrentAY'));
        return sum;
      },
"ScheduleESOP.ScheduleESOP2324_Type.ScheduleESOPEventDtls.DateOfCeasing": elem => {
        if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.ScheduleESOPEventDtls.CeasedEmployee') == "Y") {} else {
          return "";
        }
      },
"ScheduleESOP.ScheduleESOP2324_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType.TaxAttributedAmt": elem => {
        var sum = 0.0;
        var stype = "";
        stype = this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.ScheduleESOPEventDtls.SecurityType');
        var ceased = "";
        ceased = this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.ScheduleESOPEventDtls.CeasedEmployee');
        var amt = 0;
        amt = this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.TaxDeferredBFEarlierAY');
        if (stype == "FS" || stype == "PS" && ceased == "Y") {
          return amt;
        }
      },
"ScheduleESOP.ScheduleESOP2324_Type.TaxPayableCurrentAY": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.ScheduleESOPEventDtls.CeasedEmployee') == "Y" || this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.ScheduleESOPEventDtls.SecurityType') == "FS") {
          sum = this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.TaxDeferredBFEarlierAY');
        } else if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.ScheduleESOPEventDtls.CeasedEmployee') == "N") {
          if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.ScheduleESOPEventDtls.SecurityType') == "PS") {
            var tempArr1 = this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType');
            if (tempArr1 != undefined) {
              for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
                var tempElem1 = tempArr1[itQ1];
                var arr = tempElem1;
                if (this.jsonService.checkProperty(arr, "TaxAttributedAmt")) {
                  sum += arr.TaxAttributedAmt;
                }
              }
            }
          }
        }
        return sum;
      },
"ScheduleESOP.ScheduleESOP2324_Type.TotalTaxAttributedAmt23": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleESOP.ScheduleESOP2324_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TaxAttributedAmt")) {
              sum += tempElem1.TaxAttributedAmt;
            }
          }
        }
        return sum;
      },
"ScheduleESOP.ScheduleESOP2425_Type.AssessmentYear": elem => {
        if (this.jsonService.getData('ScheduleESOP.PanofStartUp') != "" && this.jsonService.getData('ScheduleESOP.DPIITRegNo') != "") {
          return "2024-25";
        }
      },
"ScheduleESOP.ScheduleESOP2425_Type.BalanceTaxCF": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.TaxDeferredBFEarlierAY') - this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.TaxPayableCurrentAY'));
        return sum;
      },
"ScheduleESOP.ScheduleESOP2425_Type.ScheduleESOPEventDtls.DateOfCeasing": elem => {
        if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.ScheduleESOPEventDtls.CeasedEmployee') == "Y") {} else {
          return "";
        }
      },
"ScheduleESOP.ScheduleESOP2425_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType.TaxAttributedAmt": elem => {
        var sum = 0.0;
        var stype = "";
        stype = this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.ScheduleESOPEventDtls.SecurityType');
        var ceased = "";
        ceased = this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.ScheduleESOPEventDtls.CeasedEmployee');
        var amt = 0;
        amt = this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.TaxDeferredBFEarlierAY');
        if (stype == "FS" || stype == "PS" && ceased == "Y") {
          return amt;
        }
      },
"ScheduleESOP.ScheduleESOP2425_Type.TaxPayableCurrentAY": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.ScheduleESOPEventDtls.CeasedEmployee') == "Y" || this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.ScheduleESOPEventDtls.SecurityType') == "FS") {
          sum = this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.TaxDeferredBFEarlierAY');
        } else if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.ScheduleESOPEventDtls.CeasedEmployee') == "N") {
          if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.ScheduleESOPEventDtls.SecurityType') == "PS") {
            var tempArr1 = this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType');
            if (tempArr1 != undefined) {
              for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
                var tempElem1 = tempArr1[itQ1];
                var arr = tempElem1;
                if (this.jsonService.checkProperty(arr, "TaxAttributedAmt")) {
                  sum += arr.TaxAttributedAmt;
                }
              }
            }
          }
        }
        return sum;
      },
"ScheduleESOP.ScheduleESOP2425_Type.TotalTaxAttributedAmt24": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleESOP.ScheduleESOP2425_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TaxAttributedAmt")) {
              sum += tempElem1.TaxAttributedAmt;
            }
          }
        }
        return sum;
      },
"ScheduleESOP.ScheduleESOP2526_Type.AssessmentYear": elem => {
        if (this.jsonService.getData('ScheduleESOP.PanofStartUp') != "" && this.jsonService.getData('ScheduleESOP.DPIITRegNo') != "") {
          return "2025-26";
        }
      },
"ScheduleESOP.ScheduleESOP2526_Type.BalanceTaxCF": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.TaxDeferredBFEarlierAY') - this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.TaxPayableCurrentAY'));
        return sum;
      },
"ScheduleESOP.ScheduleESOP2526_Type.ScheduleESOPEventDtls.DateOfCeasing": elem => {
        if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.ScheduleESOPEventDtls.CeasedEmployee') == "Y") {} else {
          return "";
        }
      },
"ScheduleESOP.ScheduleESOP2526_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType.TaxAttributedAmt": elem => {
        var sum = 0.0;
        var stype = "";
        stype = this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.ScheduleESOPEventDtls.SecurityType');
        var ceased = "";
        ceased = this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.ScheduleESOPEventDtls.CeasedEmployee');
        var amt = 0;
        amt = this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.TaxDeferredBFEarlierAY');
        if (stype == "FS" || stype == "PS" && ceased == "Y") {
          return amt;
        }
      },
"ScheduleESOP.ScheduleESOP2526_Type.TaxPayableCurrentAY": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.ScheduleESOPEventDtls.CeasedEmployee') == "Y" || this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.ScheduleESOPEventDtls.SecurityType') == "FS") {
          sum = this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.TaxDeferredBFEarlierAY');
        } else if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.ScheduleESOPEventDtls.CeasedEmployee') == "N") {
          if (this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.ScheduleESOPEventDtls.SecurityType') == "PS") {
            var tempArr1 = this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType');
            if (tempArr1 != undefined) {
              for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
                var tempElem1 = tempArr1[itQ1];
                var arr = tempElem1;
                if (this.jsonService.checkProperty(arr, "TaxAttributedAmt")) {
                  sum += arr.TaxAttributedAmt;
                }
              }
            }
          }
        }
        return sum;
      },
"ScheduleESOP.ScheduleESOP2526_Type.TotalTaxAttributedAmt25": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleESOP.ScheduleESOP2526_Type.ScheduleESOPEventDtls.ScheduleESOPEventDtlsType');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TaxAttributedAmt")) {
              sum += tempElem1.TaxAttributedAmt;
            }
          }
        }
        return sum;
      },
"ScheduleESOP.ScheduleESOP2627_Type.AssessmentYear": elem => {
        if (this.jsonService.getData('ScheduleESOP.PanofStartUp') != "" && this.jsonService.getData('ScheduleESOP.DPIITRegNo') != "") {
          return "2026-27";
        }
      },
"ScheduleESOP.ScheduleESOP2627_Type.BalanceTaxCF": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('PartB_TTI.ComputationOfTaxLiability.GrossTaxPay.TaxDeferred17');
        return sum;
      },
"ScheduleESOP.TotalTaxAttributedAmt": elem => {
        return 0;
      },
"ScheduleFA.DetailsFinancialInterest.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleFA.DetailsFinancialInterest.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleFA.DetailsForiegnBank.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleFA.DetailsForiegnBank.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleFA.DetailsImmovableProperty.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleFA.DetailsImmovableProperty.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleFA.DetailsOfAccntsHvngSigningAuth.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleFA.DetailsOfAccntsHvngSigningAuth.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleFA.DetailsOfOthSourcesIncOutsideIndia.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleFA.DetailsOfOthSourcesIncOutsideIndia.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleFA.DetailsOfTrustOutIndiaTrustee.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleFA.DetailsOfTrustOutIndiaTrustee.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleFA.DetailsOthAssets.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleFA.DetailsOthAssets.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleFA.DtlsForeignCashValueInsurance.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleFA.DtlsForeignCashValueInsurance.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleFA.DtlsForeignCustodialAcc.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleFA.DtlsForeignCustodialAcc.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleFA.DtlsForeignEquityDebtInterest.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleFA.DtlsForeignEquityDebtInterest.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleFSI.ScheduleFSIDtls.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleFSI.ScheduleFSIDtls.IncCapGain.TaxReliefinInd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = Math.min(this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncCapGain.TaxPayableinInd'), this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncCapGain.TaxPaidOutsideInd'));
        return sum;
      },
"ScheduleFSI.ScheduleFSIDtls.IncFromHP.TaxReliefinInd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = Math.min(this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromHP.TaxPayableinInd'), this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromHP.TaxPaidOutsideInd'));
        return sum;
      },
"ScheduleFSI.ScheduleFSIDtls.IncFromSal.TaxReliefinInd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = Math.min(this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromSal.TaxPaidOutsideInd'), this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromSal.TaxPayableinInd'));
        return sum;
      },
"ScheduleFSI.ScheduleFSIDtls.IncOthSrc.TaxReliefinInd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = Math.min(this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncOthSrc.TaxPayableinInd'), this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncOthSrc.TaxPaidOutsideInd'));
        return sum;
      },
"ScheduleFSI.ScheduleFSIDtls.TotalCountryWise.IncFrmOutsideInd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncCapGain.IncFrmOutsideInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncOthSrc.IncFrmOutsideInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromSal.IncFrmOutsideInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromHP.IncFrmOutsideInd');
        return sum;
      },
"ScheduleFSI.ScheduleFSIDtls.TotalCountryWise.TaxPaidOutsideInd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncCapGain.TaxPaidOutsideInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncOthSrc.TaxPaidOutsideInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromSal.TaxPaidOutsideInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromHP.TaxPaidOutsideInd');
        return sum;
      },
"ScheduleFSI.ScheduleFSIDtls.TotalCountryWise.TaxPayableinInd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncCapGain.TaxPayableinInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncOthSrc.TaxPayableinInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromSal.TaxPayableinInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromHP.TaxPayableinInd');
        return sum;
      },
"ScheduleFSI.ScheduleFSIDtls.TotalCountryWise.TaxReliefinInd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncCapGain.TaxReliefinInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncOthSrc.TaxReliefinInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromSal.TaxReliefinInd') + this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls.' + selfIndex.toString() + '.IncFromHP.TaxReliefinInd');
        return sum;
      },
"ScheduleHP.PassThroghIncome": elem => {
        var emparr = "";
        var count = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          var tempArr1 = this.jsonService.getData('ScheduleHP.PropertyDetails');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arrr = tempElem1;
              if (arrr.IfLetOut == "S") {
                count += 1;
                if (this.jsonService.checkProperty("ScheduleHP", "PropertyDetails")) {
                  var inner = "ScheduleHP.PropertyDetails." + itQ1 + ".Rentdetails.Section24B.Section24BDtls";
                }
                if (inner) {
                  if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.getLength(inner, "array") > 0) {
                    this.jsonService.setJsonDataByKey(inner, emparr);
                  }
                }
              }
              if (count == 2) {
                break;
              }
            }
          }
        }
        var ptiSum = 0.0;
        var tempArr2 = this.jsonService.getData('SchedulePTI.SchedulePTIDtls');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var arr = tempElem2;
            if (this.jsonService.checkProperty(arr, "IncFromHP")) {
              if (this.jsonService.checkProperty(arr.IncFromHP, "NetIncomeLoss")) {
                ptiSum += arr.IncFromHP.NetIncomeLoss;
              }
            }
          }
        }
        return ptiSum;
      },
"ScheduleHP.PropertyDetails.AddressDetailWithZipCode.PinCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.CountryCode') != "99") {} else {
          return "";
        }
      },
"ScheduleHP.PropertyDetails.AddressDetailWithZipCode.StateCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.CountryCode') != "" && this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.CountryCode') != "91") {
          return "99";
        } else if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.PinCode'));
        }
      },
"ScheduleHP.PropertyDetails.AddressDetailWithZipCode.ZipCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.StateCode') == "99") {} else {
          return "";
        }
      },
"ScheduleHP.PropertyDetails.AsseseeShareProperty": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 100.00;
        if (this.jsonService.getData('ScheduleHP.PropertyDetails.PropCoOwnedFlg') == "N") {
          return sum;
        } else {
          var tempArr1 = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.CoOwners');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              if (this.jsonService.checkProperty(tempElem1, "PercentShareProperty")) {
                sum -= tempElem1.PercentShareProperty;
              }
            }
          }
          return Math.round(sum * 100) / 100;
        }
      },
"ScheduleHP.PropertyDetails.CoOwners.CoOwnersSNo": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = selfIndexMap[0][1] + 1;
        return sum;
      },
"ScheduleHP.PropertyDetails.Rentdetails.AnnualLetableValue": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') == "S") {
          return 0.0;
        }
      },
"ScheduleHP.PropertyDetails.Rentdetails.AnnualOfPropOwned": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var balance = 0.0;
        var shareproperty = 0.0;
        if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') != "S") {
          var bal = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.BalanceALV');
          var share = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.AsseseeShareProperty');
          if (bal > 0) {
            balance = bal;
          }
          if (share > 0) {
            shareproperty = share;
          }
          sum = balance * shareproperty / 100;
        } else {
          sum = 0.0;
        }
        return sum;
      },
"ScheduleHP.PropertyDetails.Rentdetails.BalanceALV": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var grossrent = 0.0;
        var totaltax = 0.0;
        var gross = 0.0;
        var tax = 0.0;
        if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') != "S") {
          gross = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualLetableValue');
          tax = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.TotalUnrealizedAndTax');
          if (gross > 0) {
            grossrent = gross;
          }
          if (tax > 0) {
            totaltax = tax;
          }
          sum = Math.max(0, grossrent - totaltax);
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleHP.PropertyDetails.Rentdetails.IncomeOfHP": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var annual = 0.0;
        var deduct = 0.0;
        var arrears = 0.0;
        annual = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualOfPropOwned');
        deduct = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.TotalDeduct');
        arrears = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.ArrearsUnrealizedRentRcvd');
        sum = annual - deduct + arrears;
        return sum;
      },
"ScheduleHP.PropertyDetails.Rentdetails.IntOnBorwCap": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var limit = 200000;
        var OtherBlock = 0.0;
        var ind = 0;
        var tempArr1 = this.jsonService.getData('ScheduleHP.PropertyDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (ind == selfIndex) {
              break;
            }
            var arr = tempElem1;
            if (arr.IfLetOut == "S") {
              if (this.jsonService.checkProperty(arr, "Rentdetails")) {
                if (this.jsonService.checkProperty(arr.Rentdetails, "Section24B")) {
                  if (this.jsonService.checkProperty(arr.Rentdetails.Section24B, "TotalInterestUs24B")) {
                    OtherBlock += arr.Rentdetails.Section24B.TotalInterestUs24B;
                  }
                }
              }
            }
            ind++;
          }
        }
        sum = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.Section24B.TotalInterestUs24B');
        limit = Math.max(0, limit - OtherBlock);
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') == "S") {
            return Math.min(limit, sum);
          } else {
            if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualLetableValue') > 0) {
              return sum;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') == "S") {
            return 0;
          } else {
            if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualLetableValue') > 0) {
              return sum;
            }
          }
        }
      },
"ScheduleHP.PropertyDetails.Rentdetails.LocalTaxes": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') == "S") {
          return 0.0;
        }
      },
"ScheduleHP.PropertyDetails.Rentdetails.RentNotRealized": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') == "S") {
          return 0.0;
        }
      },
"ScheduleHP.PropertyDetails.Rentdetails.Section24B.TotalInterestUs24B": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.Section24B.Section24BDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "InterestUs24B")) {
              sum += arr.InterestUs24B;
            }
          }
        }
        return sum;
      },
"ScheduleHP.PropertyDetails.Rentdetails.ThirtyPercentOfBalance": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var fieldg = 0.0;
        var fieldf = 0.0;
        var valuef = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualOfPropOwned');
        if (valuef > 0) {
          fieldf = valuef;
        }
        if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') != "S") {
          if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.BalanceALV') > 0) {
            fieldg = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(Math.max(0, 0.3 * fieldf), 0);
          }
        }
        return fieldg;
      },
"ScheduleHP.PropertyDetails.Rentdetails.TotalDeduct": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var balance = 0.0;
        var interest = 0.0;
        var bal = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.ThirtyPercentOfBalance');
        if (bal > 0) {
          balance = bal;
        }
        var itr = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.IntOnBorwCap');
        if (itr > 0) {
          interest = itr;
        }
        var sum = balance + interest;
        return sum;
      },
"ScheduleHP.PropertyDetails.Rentdetails.TotalUnrealizedAndTax": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var rent = 0.0;
        var tax = 0.0;
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') != "S") {
          var rentrealised = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.RentNotRealized');
          if (rentrealised > 0) {
            rent = rentrealised;
          }
          var Localtax = this.jsonService.getData('ScheduleHP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.LocalTaxes');
          if (Localtax > 0) {
            tax = Localtax;
          }
          sum = rent + tax;
        }
        return sum;
      },
"ScheduleHP.PropertyDetails.TenantDetails.TenantSNo": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = selfIndexMap[0][1] + 1;
        return sum;
      },
"ScheduleHP.TotalIncomeChargeableUnHP": elem => {
        var sum = 0;
        var tempArr1 = this.jsonService.getData('ScheduleHP.PropertyDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Rentdetails")) {
              if (this.jsonService.checkProperty(tempElem1.Rentdetails, "IncomeOfHP")) {
                sum += tempElem1.Rentdetails.IncomeOfHP;
              }
            }
          }
        }
        sum += this.jsonService.getData('ScheduleHP.PassThroghIncome');
        return sum;
      },
"ScheduleIT.TotalTaxPayments": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleIT.TaxPayment');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Amt")) {
              sum += tempElem1.Amt;
            }
          }
        }
        return sum;
      },
"ScheduleOS.DividendDTAA.DateRange.Upto15Of6": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.DividendDTAA.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendDTAA.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendDTAA.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendDTAA.DateRange.Up16Of3To31Of3');
        if (sum == 0) {
          var sumDTAA = 0.0;
          var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arry1 = tempElem1;
              if (arry1.NatureOfIncome == "1ai" || arry1.NatureOfIncome == "1aiii" || arry1.ItemNoincl == "5A1ai" || arry1.ItemNoincl == "PTI_5AC1abD" || arry1.ItemNoincl == "PTI_5A1ai" || arry1.ItemNoincl == "5AC1abD" || arry1.ItemNoincl == "5ACA1a" || arry1.ItemNoincl == "PTI_5ACA1a" || arry1.ItemNoincl == "5AD1iDiv" || arry1.ItemNoincl == "PTI_5AD1iDiv") {
                if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry1.TaxRescertifiedFlag == "Y") if (this.jsonService.checkProperty(arry1, "DTAAamt")) {
                  sumDTAA += arry1.DTAAamt;
                }
              }
            }
          }
          return sumDTAA;
        }
      },
"ScheduleOS.DividendIncUs115A1aA.DateRange.Upto15Of6": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.DividendIncUs115A1aA.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115A1aA.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115A1aA.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115A1aA.DateRange.Up16Of3To31Of3');
        if (sum == 0) {
          var sumDTAA = 0.0;
          var OS_5A1ai = 0.0;
          var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.OthersGrossDtls');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arry4 = tempElem1;
              if (arry4.SourceDescription == "5A1aA") {
                if (this.jsonService.checkProperty(arry4, "SourceAmount")) {
                  OS_5A1ai += arry4.SourceAmount;
                }
              }
            }
          }
          var tempArr2 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.PTIOthersGrossDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              var arry3 = tempElem2;
              if (arry3.SourceDescription == "PTI_5A1aA") {
                if (this.jsonService.checkProperty(arry3, "SourceAmount")) {
                  OS_5A1ai += arry3.SourceAmount;
                }
              }
            }
          }
          var tempArr3 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
          if (tempArr3 != undefined) {
            for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
              var tempElem3 = tempArr3[itQ3];
              var arry = tempElem3;
              if (arry.ItemNoincl == "5A1aA" || arry.ItemNoincl == "PTI_5A1aA") {
                if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry.TaxRescertifiedFlag == "Y") if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sumDTAA += arry.DTAAamt;
                }
              }
            }
          }
          return OS_5A1ai - sumDTAA;
        }
      },
"ScheduleOS.DividendIncUs115A1ai.DateRange.Upto15Of6": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.DividendIncUs115A1ai.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115A1ai.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115A1ai.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115A1ai.DateRange.Up16Of3To31Of3');
        if (sum == 0) {
          var sumDTAA = 0.0;
          var OS_5A1ai = 0.0;
          var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.OthersGrossDtls');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arry4 = tempElem1;
              if (arry4.SourceDescription == "5A1ai") {
                if (this.jsonService.checkProperty(arry4, "SourceAmount")) {
                  OS_5A1ai += arry4.SourceAmount;
                }
              }
            }
          }
          var tempArr2 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.PTIOthersGrossDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              var arry3 = tempElem2;
              if (arry3.SourceDescription == "PTI_5A1ai") {
                if (this.jsonService.checkProperty(arry3, "SourceAmount")) {
                  OS_5A1ai += arry3.SourceAmount;
                }
              }
            }
          }
          var tempArr3 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
          if (tempArr3 != undefined) {
            for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
              var tempElem3 = tempArr3[itQ3];
              var arry = tempElem3;
              if (arry.ItemNoincl == "5A1ai" || arry.ItemNoincl == "PTI_5A1ai") {
                if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry.TaxRescertifiedFlag == "Y") if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sumDTAA += arry.DTAAamt;
                }
              }
            }
          }
          return OS_5A1ai - sumDTAA;
        }
      },
"ScheduleOS.DividendIncUs115AC.DateRange.Upto15Of6": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.DividendIncUs115AC.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115AC.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115AC.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115AC.DateRange.Up16Of3To31Of3');
        if (sum == 0) {
          var sumDTAA = 0.0;
          var OS_5AC = 0.0;
          var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.OthersGrossDtls');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arry4 = tempElem1;
              if (arry4.SourceDescription == "5AC1abD") {
                if (this.jsonService.checkProperty(arry4, "SourceAmount")) {
                  OS_5AC += arry4.SourceAmount;
                }
              }
            }
          }
          var tempArr2 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.PTIOthersGrossDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              var arry3 = tempElem2;
              if (arry3.SourceDescription == "PTI_5AC1abD") {
                if (this.jsonService.checkProperty(arry3, "SourceAmount")) {
                  OS_5AC += arry3.SourceAmount;
                }
              }
            }
          }
          var tempArr3 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
          if (tempArr3 != undefined) {
            for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
              var tempElem3 = tempArr3[itQ3];
              var arry = tempElem3;
              if (arry.ItemNoincl == "5AC1abD" || arry.ItemNoincl == "PTI_5AC1abD") {
                if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry.TaxRescertifiedFlag == "Y") if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sumDTAA += arry.DTAAamt;
                }
              }
            }
          }
          return OS_5AC - sumDTAA;
        }
      },
"ScheduleOS.DividendIncUs115ACA.DateRange.Upto15Of6": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.DividendIncUs115ACA.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115ACA.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115ACA.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115ACA.DateRange.Up16Of3To31Of3');
        if (sum == 0) {
          var sumDTAA = 0.0;
          var OS_5ACA = 0.0;
          var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.OthersGrossDtls');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arry4 = tempElem1;
              if (arry4.SourceDescription == "5ACA1a") {
                if (this.jsonService.checkProperty(arry4, "SourceAmount")) {
                  OS_5ACA += arry4.SourceAmount;
                }
              }
            }
          }
          var tempArr2 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.PTIOthersGrossDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              var arry3 = tempElem2;
              if (arry3.SourceDescription == "PTI_5ACA1a") {
                if (this.jsonService.checkProperty(arry3, "SourceAmount")) {
                  OS_5ACA += arry3.SourceAmount;
                }
              }
            }
          }
          var tempArr3 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
          if (tempArr3 != undefined) {
            for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
              var tempElem3 = tempArr3[itQ3];
              var arry = tempElem3;
              if (arry.ItemNoincl == "5ACA1a" || arry.ItemNoincl == "PTI_5ACA1a") {
                if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry.TaxRescertifiedFlag == "Y") if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sumDTAA += arry.DTAAamt;
                }
              }
            }
          }
          return OS_5ACA - sumDTAA;
        }
      },
"ScheduleOS.DividendIncUs115AD1i.DateRange.Upto15Of6": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.DividendIncUs115AD1i.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115AD1i.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115AD1i.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115AD1i.DateRange.Up16Of3To31Of3');
        if (sum == 0) {
          var sumDTAA = 0.0;
          var OS_5AD1i = 0.0;
          var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.OthersGrossDtls');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arry4 = tempElem1;
              if (arry4.SourceDescription == "5AD1iDiv") {
                if (this.jsonService.checkProperty(arry4, "SourceAmount")) {
                  OS_5AD1i += arry4.SourceAmount;
                }
              }
            }
          }
          var tempArr2 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.PTIOthersGrossDtls');
          if (tempArr2 != undefined) {
            for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
              var tempElem2 = tempArr2[itQ2];
              var arry3 = tempElem2;
              if (arry3.SourceDescription == "PTI_5AD1iDiv") {
                if (this.jsonService.checkProperty(arry3, "SourceAmount")) {
                  OS_5AD1i += arry3.SourceAmount;
                }
              }
            }
          }
          var tempArr3 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
          if (tempArr3 != undefined) {
            for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
              var tempElem3 = tempArr3[itQ3];
              var arry = tempElem3;
              if (arry.ItemNoincl == "5AD1iDiv" || arry.ItemNoincl == "PTI_5AD1iDiv") {
                if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry.TaxRescertifiedFlag == "Y") if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sumDTAA += arry.DTAAamt;
                }
              }
            }
          }
          return OS_5AD1i - sumDTAA;
        }
      },
"ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of6": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDA.DateRange.Up16Of3To31Of3');
        if (sum == 0) {
          var sumDTAA = 0.0;
          var OS_5BBDA = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.DividendOthThan22e') - Math.max(this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Deductions.IntExp57') - Math.max(this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Dividend22e'), 0), 0);
          var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arry = tempElem1;
              if (arry.ItemNoincl == "56i") {
                if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry.TaxRescertifiedFlag == "Y") if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sumDTAA += arry.DTAAamt;
                }
              }
            }
          }
          return OS_5BBDA - sumDTAA;
        }
      },
"ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Upto15Of6": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of3To31Of3') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.DividendIncUs115BBDAaiii.DateRange.Up16Of9To15Of12');
        if (sum == 0) {
          var sumDTAA = 0.0;
          var OS_5BBDA = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Dividend22f');
          var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arry = tempElem1;
              if (arry.ItemNoincl == "56i_f") {
                if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry.TaxRescertifiedFlag == "Y") if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sumDTAA += arry.DTAAamt;
                }
              }
            }
          }
          return OS_5BBDA - sumDTAA;
        }
      },
"ScheduleOS.IncChargeable": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.TotOthSrcNoRaceHorse') + Math.max(0, this.jsonService.getData('ScheduleOS.IncFromOwnHorse.BalanceOwnRaceHorse'));
        return sum;
      },
"ScheduleOS.IncFrmLottery.DateRange.Upto15Of6": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.IncFrmLottery.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.IncFrmLottery.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.IncFrmLottery.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.IncFrmLottery.DateRange.Up16Of3To31Of3');
        if (sum == 0) {
          var OS_sl1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.LtryPzzlChrgblUs115BB');
          var sumDTAA = 0.0;
          var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arry = tempElem1;
              if (arry.ItemNoincl == "5BB") {
                if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry.TaxRescertifiedFlag == "Y") if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sumDTAA += arry.DTAAamt;
                }
              }
            }
          }
          return OS_sl1 - sumDTAA;
        }
      },
"ScheduleOS.IncFrmOnGames.DateRange.Upto15Of6": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.IncFrmOnGames.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.IncFrmOnGames.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.IncFrmOnGames.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.IncFrmOnGames.DateRange.Up16Of3To31Of3');
        if (sum == 0) {
          var OS_sl2 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChrgblUs115BBJ');
          var sumDTAA = 0.0;
          var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arry = tempElem1;
              if (arry.ItemNoincl == "5BBJ") {
                if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry.TaxRescertifiedFlag == "Y") if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sumDTAA += arry.DTAAamt;
                }
              }
            }
          }
          return OS_sl2 - sumDTAA;
        }
      },
"ScheduleOS.IncFromOwnHorse.BalanceOwnRaceHorse": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.IncFromOwnHorse.Receipts') - this.jsonService.getData('ScheduleOS.IncFromOwnHorse.DeductSec57') + this.jsonService.getData('ScheduleOS.IncFromOwnHorse.AmtNotDeductibleUs58') + this.jsonService.getData('ScheduleOS.IncFromOwnHorse.ProfitChargTaxUs59');
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.AnyOtherIncome": elem => {
        var sumOth = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.OthersInc.OthersIncDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "OthAmount")) {
              sumOth += tempElem1.OthAmount;
            }
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.FamilyPension') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncomeNotified89AOS') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncomeNotifiedOther89AOS') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncomeNotifiedPrYr89AOS') + sumOth + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.SumRecdPrYrBusTRU562xii') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.SumRecdPrYrLifIns562xiii');
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.BalanceNoRaceHorse": elem => {
        var sumOut = 0.0;
        var sum1a = 0.0;
        var sum1b = 0.0;
        var sum1c = 0.0;
        var sum1d = 0.0;
        var sum1aiii = 0.0;
        var sumabcd = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arry = tempElem1;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry.TaxRescertifiedFlag == "Y") {
              if (arry.NatureOfIncome == "1ai") {
                if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sum1a += arry.DTAAamt;
                }
              } else if (arry.NatureOfIncome == "1b") {
                if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sum1b += arry.DTAAamt;
                }
              } else if (arry.NatureOfIncome == "1c") {
                if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sum1c += arry.DTAAamt;
                }
              } else if (arry.NatureOfIncome == "1d") {
                if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sum1d += arry.DTAAamt;
                }
              } else if (arry.NatureOfIncome == "1aiii") {
                if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sum1aiii += arry.DTAAamt;
                }
              }
            }
            sumabcd = sum1a + sum1b + sum1c + sum1d + sum1aiii;
          }
        }
        sumOut = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.GrossIncChrgblTaxAtAppRate') - sumabcd - this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Deductions.TotDeductions') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.AmtNotDeductibleUs58') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.ProfitChargTaxUs59') - this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Increliefus89AOS');
        return sumOut;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.Deductions.DeductionUs57iia": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          sum = Math.min(this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.FamilyPension') / 3, 25000);
        } else {
          sum = Math.min(this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.FamilyPension') / 3, 15000);
        }
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.Deductions.Depreciation": elem => {
        var sum = 0.0;
        var rent = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.RentFromMachPlantBldgs');
        if (rent == 0) {
          return sum;
        }
      },
"ScheduleOS.IncOthThanOwnRaceHorse.Deductions.TotDeductions": elem => {
        var sum = 0.0;
        var b = 0.0;
        var expenses = 0.0;
        var ded57 = 0.0;
        ded57 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Deductions.DeductionUs57iia');
        b = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Deductions.Depreciation');
        expenses = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Deductions.Expenses');
        var rent = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.RentFromMachPlantBldgs');
        var intexp57 = 0.0;
        intexp57 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Deductions.IntExp57');
        if (rent == 0) {
          b = 0;
        }
        sum = expenses + ded57 + intexp57 + b;
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.Deductions.UsrIntExp57": elem => {
        var div = 0.0;
        div += this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.DividendOthThan22e');
        div += this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Dividend22e');
        var sum = 0.0;
        if (div > 0) {} else {
          sum = 0.0;
          if (parseFloat(elem.value) != sum) {
            this.jsonService.globalVariables.set("recomputeOS3c", true);
          }
          return sum;
        }
      },
"ScheduleOS.IncOthThanOwnRaceHorse.DividendGross": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Dividend22e') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.DividendOthThan22e') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Dividend22f');
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.GrossIncChrgblTaxAtAppRate": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.DividendGross') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.InterestGross') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.RentFromMachPlantBldgs') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Tot562x') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.AnyOtherIncome');
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS.ApplicableRate": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS.' + selfIndex.toString() + '.TaxRescertifiedFlag') == "Y") {
          sum = Math.min(this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS.' + selfIndex.toString() + '.RateAsPerTreaty'), this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS.' + selfIndex.toString() + '.RateAsPerITAct'));
        }
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS.TaxRescertifiedFlag": elem => {
        var val = "";
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI") {
          return val;
        }
      },
"ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.TotalAmtTaxUsDTAASchOs": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arrayDTAA = tempElem1;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arrayDTAA.TaxRescertifiedFlag == "Y") {
              if (this.jsonService.checkProperty(arrayDTAA, "DTAAamt")) {
                sum += arrayDTAA.DTAAamt;
              }
            }
          }
        }
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.IncChargeableSpecialRates": elem => {
        var sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.LtryPzzlChrgblUs115BB') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChrgblUs115BBJ') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChrgblUs115BBE') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.TaxAccumulatedBalRecPF.TotalIncomeBenefit') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.OthersGross') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.PassThrIncOSChrgblSplRate');
        var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arry = tempElem1;
            if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arry.TaxRescertifiedFlag == "Y") {
              if (arry.ItemNoincl == "56i" || arry.ItemNoincl == "56i_f" || arry.ItemNoincl == "56" || arry.ItemNoincl == "562iii" || arry.ItemNoincl == "562x") {
                if (this.jsonService.checkProperty(arry, "DTAAamt")) {
                  sum += arry.DTAAamt;
                }
              }
            }
          }
        }
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.IncChrgblUs115BBE": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.CashCreditsUs68') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.UnExplndInvstmntsUs69') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.UnExplndMoneyUs69A') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.UnDsclsdInvstmntsUs69B') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.UnExplndExpndtrUs69C') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.AmtBrwdRepaidOnHundiUs69D');
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.IncomeNotified89AOS": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncomeNotified89ATypeOS');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "NOT89AAmount")) {
              sum += tempElem1.NOT89AAmount;
            }
          }
        }
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.InterestGross": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IntrstFrmSavingBank') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IntrstFrmTermDeposit') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IntrstFrmIncmTaxRefund') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.NatofPassThrghIncome') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IntrstSec10XIFirstProviso') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IntrstSec10XISecondProviso') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IntrstSec10XIIFirstProviso') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IntrstSec10XIISecondProviso') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IntrstFrmOthers');
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.OthersGross": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.OthersGrossDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "SourceAmount")) {
              sum += tempElem1.SourceAmount;
            }
          }
        }
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.PassThrIncOSChrgblSplRate": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.PTIOthersGrossDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "SourceAmount")) {
              sum += tempElem1.SourceAmount;
            }
          }
        }
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.TaxAccumulatedBalRecPF.TotalIncomeBenefit": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.TaxAccumulatedBalRecPF.TaxAccmltdBalRecPFDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "IncomeBenefit")) {
              sum += tempElem1.IncomeBenefit;
            }
          }
        }
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.TaxAccumulatedBalRecPF.TotalTaxBenefit": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.TaxAccumulatedBalRecPF.TaxAccmltdBalRecPFDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TaxBenefit")) {
              sum += tempElem1.TaxBenefit;
            }
          }
        }
        return sum;
      },
"ScheduleOS.IncOthThanOwnRaceHorse.Tot562x": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Aggrtvaluewithoutcons562x') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Immovpropwithoutcons562x') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Immovpropinadeqcons562x') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Anyotherpropwithoutcons562x') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Anyotherpropinadeqcons562x');
        return sum;
      },
"ScheduleOS.NOT89A.DateRange.Upto15Of6": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Upto15Of9') + this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Up16Of9To15Of12') + this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Up16Of12To15Of3') + this.jsonService.getData('ScheduleOS.NOT89A.DateRange.Up16Of3To31Of3');
        if (sum == 0) {
          var diff = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncomeNotified89AOS') - this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.Increliefus89AOS');
          return Math.max(0, diff);
        }
      },
"ScheduleOS.TotOthSrcNoRaceHorse": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargeableSpecialRates') + Math.max(0, this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.BalanceNoRaceHorse'));
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.LTCG_Others.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Others.AmountOfInc') - this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Others.CurrYrLossShareByInvstFund');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.LTCG_Sec112A.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Sec112A.AmountOfInc') - this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Sec112A.CurrYrLossShareByInvstFund');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.LongTermCG.AmountOfInc": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Others.AmountOfInc') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Sec112A.AmountOfInc');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.LongTermCG.CurrYrLossShareByInvstFund": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Others.CurrYrLossShareByInvstFund') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Sec112A.CurrYrLossShareByInvstFund');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.LongTermCG.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Others.NetIncomeLoss') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Sec112A.NetIncomeLoss');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.LongTermCG.TDSAmount": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Others.TDSAmount') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.LTCG_Sec112A.TDSAmount');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.STCG_Others.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.STCG_Others.AmountOfInc') - this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.STCG_Others.CurrYrLossShareByInvstFund');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.STCG_Sec111A.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.STCG_Sec111A.AmountOfInc') - this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.STCG_Sec111A.CurrYrLossShareByInvstFund');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.ShortTermCG.AmountOfInc": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.STCG_Sec111A.AmountOfInc') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.STCG_Others.AmountOfInc');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.ShortTermCG.CurrYrLossShareByInvstFund": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.STCG_Sec111A.CurrYrLossShareByInvstFund') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.STCG_Others.CurrYrLossShareByInvstFund');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.ShortTermCG.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.ShortTermCG.AmountOfInc') - this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.ShortTermCG.CurrYrLossShareByInvstFund');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.CapitalGainsPTI.ShortTermCG.TDSAmount": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.STCG_Sec111A.TDSAmount') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.CapitalGainsPTI.STCG_Others.TDSAmount');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.IncClmdPTI.Sec23FBB.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.Sec23FBB.AmountOfInc');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.IncClmdPTI.SecBIncExmptDtl.SecBCIncExmptDtl.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.SecBIncExmptDtl.SecBCIncExmptDtl.AmountOfInc');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.IncClmdPTI.SecCIncExmptDtl.SecBCIncExmptDtl.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.SecCIncExmptDtl.SecBCIncExmptDtl.AmountOfInc');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.IncClmdPTI.TotalSec23FBB.AmountOfInc": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.Sec23FBB.AmountOfInc') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.SecBIncExmptDtl.SecBCIncExmptDtl.AmountOfInc') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.SecCIncExmptDtl.SecBCIncExmptDtl.AmountOfInc');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.IncClmdPTI.TotalSec23FBB.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.Sec23FBB.NetIncomeLoss') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.SecBIncExmptDtl.SecBCIncExmptDtl.NetIncomeLoss') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.SecCIncExmptDtl.SecBCIncExmptDtl.NetIncomeLoss');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.IncClmdPTI.TotalSec23FBB.TDSAmount": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.Sec23FBB.TDSAmount') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.SecBIncExmptDtl.SecBCIncExmptDtl.TDSAmount') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncClmdPTI.SecCIncExmptDtl.SecBCIncExmptDtl.TDSAmount');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.IncFromHP.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncFromHP.AmountOfInc') - this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.IncFromHP.CurrYrLossShareByInvstFund');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.IncOthSrc.AmountOfInc": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.OS_Others.AmountOfInc') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.OS_Dividend.AmountOfInc');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.IncOthSrc.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.OS_Others.NetIncomeLoss') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.OS_Dividend.NetIncomeLoss');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.IncOthSrc.TDSAmount": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.OS_Others.TDSAmount') + this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.OS_Dividend.TDSAmount');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.OS_Dividend.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.OS_Dividend.AmountOfInc');
        return sum;
      },
"SchedulePTI.SchedulePTIDtls.OS_Others.NetIncomeLoss": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = this.jsonService.getData('SchedulePTI.SchedulePTIDtls.' + selfIndex.toString() + '.OS_Others.AmountOfInc');
        return sum;
      },
"ScheduleS.AllwncExemptUs10.AllwncExemptUs10Dtls.SalOthAmount": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var hra = 0.0;
        hra = this.jsonService.getData('ScheduleS.Section10_13A.EligbleExmpAllwncUs13A');
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N" && (this.jsonService.getData('ScheduleS.AllwncExemptUs10.AllwncExemptUs10Dtls.' + selfIndex.toString() + '.SalNatureDesc') == "10(5)" || this.jsonService.getData('ScheduleS.AllwncExemptUs10.AllwncExemptUs10Dtls.' + selfIndex.toString() + '.SalNatureDesc') == "10(13A)" || this.jsonService.getData('ScheduleS.AllwncExemptUs10.AllwncExemptUs10Dtls.' + selfIndex.toString() + '.SalNatureDesc') == "10(14)(i)" || this.jsonService.getData('ScheduleS.AllwncExemptUs10.AllwncExemptUs10Dtls.' + selfIndex.toString() + '.SalNatureDesc') == "10(14)(ii)")) {
          return 0;
        } else if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y" && this.jsonService.getData('ScheduleS.AllwncExemptUs10.AllwncExemptUs10Dtls.' + selfIndex.toString() + '.SalNatureDesc') == "10(13A)") {
          return hra;
        }
      },
"ScheduleS.AllwncExtentExemptUs10": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleS.AllwncExemptUs10.AllwncExemptUs10Dtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "SalOthAmount")) {
              sum += tempElem1.SalOthAmount;
            }
          }
        }
        return sum;
      },
"ScheduleS.DeductionUS16": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleS.DeductionUnderSection16ia');
        sum += this.jsonService.getData('ScheduleS.EntertainmntalwncUs16ii');
        sum += this.jsonService.getData('ScheduleS.ProfessionalTaxUs16iii');
        return sum;
      },
"ScheduleS.DeductionUnderSection16ia": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          sum = Math.min(this.jsonService.getData('ScheduleS.NetSalary'), 75000);
        } else {
          sum = Math.min(this.jsonService.getData('ScheduleS.NetSalary'), 50000);
        }
        return sum;
      },
"ScheduleS.EntertainmntalwncUs16ii": elem => {
        var flagPensionersOnly = true;
        var tempArr1 = this.jsonService.getData('ScheduleS.Salaries');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arrSal = tempElem1;
            var arrNOE = "";
            if (this.jsonService.checkProperty(arrSal, "NatureOfEmployment")) {
              arrNOE = arrSal.NatureOfEmployment;
            }
            if (arrNOE == "CGOV" || arrNOE == "SGOV" || arrNOE == "PSU" || arrNOE == "") {
              flagPensionersOnly = false;
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N" || flagPensionersOnly) {
          return 0;
        } else if (parseFloat(elem.value) != 0 && parseFloat(elem.value) != this.jsonService.globalVariables.get("entertainmentAlw16Ii")) {
          return parseFloat(elem.value);
        } else {
          return this.jsonService.globalVariables.get("entertainmentAlw16Ii");
        }
      },
"ScheduleS.Increliefus89A": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI") {
          return "";
        }
      },
"ScheduleS.NetSalary": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleS.TotalGrossSalary');
        sum -= this.jsonService.getData('ScheduleS.AllwncExtentExemptUs10');
        sum -= this.jsonService.getData('ScheduleS.Increliefus89A');
        return Math.max(0, sum);
      },
"ScheduleS.ProfessionalTaxUs16iii": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return 0;
        } else if (parseFloat(elem.value) != 0 && parseFloat(elem.value) != this.jsonService.globalVariables.get("professionalTaxUs16Iii")) {
          return parseFloat(elem.value);
        } else {
          return this.jsonService.globalVariables.get("professionalTaxUs16Iii");
        }
      },
"ScheduleS.Salaries.AddressDetail.StateCode": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.AddressDetail.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.AddressDetail.PinCode'));
        }
      },
"ScheduleS.Salaries.Salarys.GrossSalary": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.Salarys.Salary');
        sum += this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.Salarys.ValueOfPerquisites');
        sum += this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.Salarys.ProfitsinLieuOfSalary');
        sum += this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.Salarys.IncomeNotified89A');
        sum += this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.Salarys.IncomeNotifiedOther89A');
        sum += this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.Salarys.IncomeNotifiedPrYr89A');
        return sum;
      },
"ScheduleS.Salaries.Salarys.IncomeNotified89A": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.Salarys.IncomeNotified89AType');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "NOT89AAmount")) {
              sum += tempElem1.NOT89AAmount;
            }
          }
        }
        return sum;
      },
"ScheduleS.Salaries.Salarys.ProfitsinLieuOfSalary": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.Salarys.NatureOfProfitInLieuOfSalary.OthersIncDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "OthAmount")) {
              sum += tempElem1.OthAmount;
            }
          }
        }
        return sum;
      },
"ScheduleS.Salaries.Salarys.Salary": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.Salarys.NatureOfSalary.OthersIncDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "OthAmount")) {
              sum += tempElem1.OthAmount;
            }
          }
        }
        return sum;
      },
"ScheduleS.Salaries.Salarys.ValueOfPerquisites": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleS.Salaries.' + selfIndex.toString() + '.Salarys.NatureOfPerquisites.OthersIncDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "OthAmount")) {
              sum += tempElem1.OthAmount;
            }
          }
        }
        return sum;
      },
"ScheduleS.Section10_13A.ActlHRARecv": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleS.Salaries');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            var tempArr2 = [];
            if (this.jsonService.checkProperty(arr, "Salarys")) {
              if (this.jsonService.checkProperty(arr.Salarys, "NatureOfSalary")) {
                if (this.jsonService.checkProperty(arr.Salarys.NatureOfSalary, "OthersIncDtls")) {
                  tempArr2 = arr.Salarys.NatureOfSalary.OthersIncDtls;
                }
              }
            }
            if (tempArr2 != undefined) {
              for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
                let tempElem2 = tempArr2[itQ2];
                if (this.jsonService.checkProperty(arr, "Salarys")) {
                  if (this.jsonService.checkProperty(arr.Salarys, "NatureOfSalary")) {
                    if (this.jsonService.checkProperty(arr.Salarys.NatureOfSalary, "OthersIncDtls")) {
                      var arr2 = tempElem2;
                    }
                  }
                }
                if (arr2.NatureDesc == "4") {
                  if (this.jsonService.checkProperty(arr2, "OthAmount")) {
                    sum += arr2.OthAmount;
                  }
                }
              }
            }
          }
        }
        return sum;
      },
"ScheduleS.Section10_13A.ActlRentPaid10Per": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('ScheduleS.Section10_13A.ActlRentPaid') - 0.1 * this.jsonService.getData('ScheduleS.Section10_13A.DtlsSalUsSec171');
        if (sum > 0) {
          return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
        } else {
          return 0;
        }
      },
"ScheduleS.Section10_13A.EligbleExmpAllwncUs13A": elem => {
        var sum = 0.0;
        sum = Math.min(this.jsonService.getData('ScheduleS.Section10_13A.ActlHRARecv'), this.jsonService.getData('ScheduleS.Section10_13A.ActlRentPaid10Per'), this.jsonService.getData('ScheduleS.Section10_13A.Sal40Or50Per'));
        if (sum < 0) {
          return 0;
        } else {
          return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
        }
      },
"ScheduleS.Section10_13A.Placeofwork": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          return this.jsonService.globalVariables.get("place");
        } else {
          return "";
        }
      },
"ScheduleS.TotIncUnderHeadSalaries": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleS.NetSalary') - this.jsonService.getData('ScheduleS.DeductionUS16'));
        return sum;
      },
"ScheduleS.TotalGrossSalary": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleS.Salaries');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Salarys")) {
              if (this.jsonService.checkProperty(tempElem1.Salarys, "GrossSalary")) {
                sum += tempElem1.Salarys.GrossSalary;
              }
            }
          }
        }
        return sum;
      },
"ScheduleSI.ScheduleSI_TE1": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "ScheduleSI_TE9")) {
              sum += tempElem1.ScheduleSI_TE9;
            }
          }
        }
        return sum;
      },
"ScheduleSI.SplCodeRateTax.ScheduleSI_TE9": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var a = 0.0;
        var xntr = 0;
        var xsr = 0;
        var xssr = 0;
        var xnr = 0;
        var status = this.jsonService.getData('PartA_GEN1.PersonalInfo.Status');
        var res = this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus');
        var Exemption = 0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          xntr = 1;
        }
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1966-04-01") > 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB'), "1946-04-01") > 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        if (xntr == 1) {
          Exemption = 400000;
        } else {
          Exemption = 250000;
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              Exemption = 500000;
            } else if (xsr == 1) {
              Exemption = 300000;
            }
          }
        }
        var AdjTI = this.jsonService.getData('PartB_TI.TotalIncome') - this.jsonService.getData('ScheduleSI.TotSplRateInc');
        var partbSetoffInc = Math.max(0, Exemption - AdjTI);
        if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') != "2A" && this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') != "21" && this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') != "1A" && this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') != "22" && this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') != "PTI_STCG20P" && this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') != "PTI_LTCG12_5P112A") {
          var sum = 0.0;
          if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "1") {
            sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.TaxAccumulatedBalRecPF.TotalIncomeBenefit');
            return sum;
          }
          sum = this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc');
          return sum;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "1A") {
          var sum = 0.0;
          var adj = 0.0;
          var amount = 0.0;
          var setoff = 0.0;
          if (res != "NRI") {
            setoff = Math.max(partbSetoffInc - adj, 0);
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc') - setoff, 0);
          } else {
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc'), 0);
          }
          return amount;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_STCG20P") {
          var sum = 0.0;
          var adj = 0.0;
          var amount = 0.0;
          var setoff = 0.0;
          if (res != "NRI") {
            var tempArr1 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
            if (tempArr1 != undefined) {
              for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
                var tempElem1 = tempArr1[itQ1];
                var arr = tempElem1;
                if (arr.SecCode == "1A") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                }
              }
            }
            setoff = Math.max(partbSetoffInc - adj, 0);
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc') - setoff, 0);
          } else {
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc'), 0);
          }
          return amount;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "21") {
          var sum = 0.0;
          var adj = 0.0;
          var amount = 0.0;
          var setoff = 0.0;
          var rate = 0.0;
          if (res != "NRI") {
            var tempArr2 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
            if (tempArr2 != undefined) {
              for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
                var tempElem2 = tempArr2[itQ2];
                var arr = tempElem2;
                if (arr.SecCode == "1A") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                } else if (arr.SecCode == "PTI_STCG20P") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                }
              }
            }
            setoff = Math.max(partbSetoffInc - adj, 0);
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc') - setoff, 0);
          } else {
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc'), 0);
          }
          return amount;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "22") {
          var sum = 0.0;
          var adj = 0.0;
          var amount = 0.0;
          var setoff = 0.0;
          if (res != "NRI") {
            var tempArr3 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
            if (tempArr3 != undefined) {
              for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
                var tempElem3 = tempArr3[itQ3];
                var arr = tempElem3;
                if (arr.SecCode == "1A") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                } else if (arr.SecCode == "PTI_STCG20P") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                } else if (arr.SecCode == "21") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                }
              }
            }
            setoff = Math.max(partbSetoffInc - adj, 0);
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc') - setoff, 0);
          } else {
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc'), 0);
          }
          return amount;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "2A") {
          var sum = 0.0;
          var adj = 0.0;
          var amount = 0.0;
          var setoff = 0.0;
          var inc = 0.0;
          if (res != "NRI") {
            var tempArr4 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
            if (tempArr4 != undefined) {
              for (let itQ4 = 0; itQ4 < tempArr4.length; itQ4++) {
                var tempElem4 = tempArr4[itQ4];
                var arr = tempElem4;
                if (arr.SecCode == "1A") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                } else if (arr.SecCode == "PTI_STCG20P") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                } else if (arr.SecCode == "21") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                } else if (arr.SecCode == "22") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                }
              }
            }
            setoff = Math.max(partbSetoffInc - adj, 0);
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc') - setoff, 0);
          } else {
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc'), 0);
          }
          return amount;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_LTCG12_5P112A") {
          var sum = 0.0;
          var adj = 0.0;
          var amount = 0.0;
          var setoff = 0.0;
          var exem = 125000;
          var exemadj = 0.0;
          var inc = 0.0;
          var adjinc = 0.0;
          if (res != "NRI") {
            var tempArr5 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
            if (tempArr5 != undefined) {
              for (let itQ5 = 0; itQ5 < tempArr5.length; itQ5++) {
                var tempElem5 = tempArr5[itQ5];
                var arr = tempElem5;
                if (arr.SecCode == "1A") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                } else if (arr.SecCode == "PTI_STCG20P") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                } else if (arr.SecCode == "21") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                } else if (arr.SecCode == "22") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                } else if (arr.SecCode == "2A") {
                  if (this.jsonService.checkProperty(arr, "SplRateInc")) {
                    adj += arr.SplRateInc;
                  }
                }
              }
            }
            setoff = Math.max(partbSetoffInc - adj, 0);
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc') - setoff, 0);
          } else {
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRateInc'), 0);
          }
          return amount;
        }
      },
"ScheduleSI.SplCodeRateTax.SplRateInc": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var a = 0.0;
        var sum = 0.0;
        var BFLA30P = 0.0;
        var CG_A7b = 0.0;
        var STCG_DTAA_A7b = 0.0;
        var CG_A4e = 0.0;
        var BFLA15P = 0.0;
        var BFLA12_5P = 0.0;
        var BFLAST20P = 0.0;
        var STCG_DTAA_A2e_111A = 0.0;
        var STCG_DTAA_A3a = 0.0;
        var CG_A7a = 0.0;
        var STCG_DTAA_A7a = 0.0;
        var CG_A2iie = 0.0;
        var CG_A2iie20 = 0.0;
        var BFLA20P = 0.0;
        var CG_A2iei = 0.0;
        var CG_A3a = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRITransacSec48Dtl.NRItaxSTTPaid');
        var CG_B1e12_5 = 0.0;
        var LTCG_DTAA_B1e = 0.0;
        var CG_B4c12_5 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIProvisoSec48.BalanceCG');
        var CG_B2ie = 0.0;
        var LTCG_DTAA_B4ciii = 0.0;
        var CG_B8e12_5 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofAssetNADtls.SaleofAssetNA.CapgainonAssets');
        var LTCG_DTAA_B8e12_5 = 0.0;
        var CG_B9e12_5 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.TotalAmtDeemedLtcg');
        var LTCG_DTAA_B9_12_5 = 0.0;
        //var CG_B8f12_5 = 0.0
        var BFLA10P = 0.0;
        var CG_B3c12_5 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleOfEquityShareUs112A.CapgainonAssets');
        var LTCG_DTAA_B3c_112A12_5P = 0.0;
        var CG_B10a112_5 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.PassThrIncNatureLTCGUs112A12_5Per');
        var LTCG_DTAA_B10a1 = 0.0;
        var LTCG_DTAA_B2ie = 0.0;
        var LTCG_DTAA_B3e_112 = 0.0;
        var CG_B10a212_5 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.PassThrIncNatureLTCG12_5Per');
        var LTCG_DTAA_B10a2 = 0.0;
        var CG_B7c12_5 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleofForeignAsset.BalonSpeciAsset');
        var LTCG_DTAA_B7c12_5 = 0.0;
        var CG_B6c12_5 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRISaleOfEquityShareUs112A.CapgainonAssets');
        var LTCG_DTAA_B6c12_5P = 0.0;
        var CG_B6iiie = 0.0;
        var CG_B6iiie12_5 = 0.0;
        var LTCG_DTAA_B6e_115AD = 0.0;
        var LTCG_DTAA_B6e_115AD12_5P = 0.0;
        var CG_B2iie12_5 = 0.0;
        var LTCG_DTAA_B2iie_115ACA = 0.0;
        var CG_B5iie12_5 = 0.0;
        var LTCG_DTAA_B5e_115AC = 0.0;
        var LTCG_DTAA_B6iie_115AC = 0.0;
        var LTCG_DTAA_B5ie12_5_112C = 0.0;
        var CG_B5ie12_5 = 0.0;
        var CG_115BeiDTTA = 0.0;
        var totals20p = 0.0;
        var total30p = 0.0;
        var total12_5p = 0.0;
        var CG_B5iiie12_5 = 0;
        var SISecCode = this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode');
        var SIeditable = this.jsonService.getData('ScheduleSI.EditAutopoulatedDetail');
        if (SIeditable == "N" || SIeditable == "") {
          if (SISecCode == "1A" || SISecCode == "5AD1biip" || SISecCode == "21" || SISecCode == "22" || SISecCode == "21ciii" || SISecCode == "2A" || SISecCode == "5AC1c" || SISecCode == "5ACA1b" || SISecCode == "5ADii" || SISecCode == "5ADiiiP" || SISecCode == "5Eb" || SISecCode == "5ADiii" || SISecCode == "PTI_STCG20P" || SISecCode == "PTI_STCG30P" || SISecCode == "PTI_LTCG12_5P112A" || SISecCode == "PTI_LTCG12_5P") {
            BFLA30P = this.jsonService.getData('ScheduleBFLA.STCG30Per.IncBFLA.IncOfCurYrAfterSetOffBFLosses');
            //1. A7b - PTI_30%
            var tempArr1 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
            if (tempArr1 != undefined) {
              for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
                var tempElem1 = tempArr1[itQ1];
                var STCGDTAAArr = tempElem1;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || STCGDTAAArr.TaxRescertifiedFlag == "Y") && STCGDTAAArr.ItemNoincl == "A7b") {
                  if (this.jsonService.checkProperty(STCGDTAAArr, "DTAAamt")) {
                    STCG_DTAA_A7b += STCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            //fmt.Println("\n dddddddddddddd       STCG_DTAA_A7b  :",STCG_DTAA_A7b)
            CG_A7b = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCG30Per') - STCG_DTAA_A7b;
            if (CG_A7b < 0) {
              CG_A7b = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_A7b  :",CG_A7b)
              CG_A7b = Math.min(BFLA30P, CG_A7b);
              BFLA30P = Math.max(0, BFLA30P - CG_A7b);
            }
            //2. A4e  - 115AD
            CG_A4e = BFLA30P;
            //fmt.Println("\n dddddddddddddd       CG_A4e  :",CG_A4e)	
            //------------------------------------------------
            BFLAST20P = this.jsonService.getData('ScheduleBFLA.STCG20Per.IncBFLA.IncOfCurYrAfterSetOffBFLosses');
            //1.A2ie + A3a
            var tempArr2 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
            if (tempArr2 != undefined) {
              for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
                var tempElem2 = tempArr2[itQ2];
                var STCGDTAAArr = tempElem2;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || STCGDTAAArr.TaxRescertifiedFlag == "Y") && STCGDTAAArr.ItemNoincl == "A2e_111A") {
                  if (this.jsonService.checkProperty(STCGDTAAArr, "DTAAamt")) {
                    STCG_DTAA_A2e_111A += STCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            var tempArr3 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT');
            if (tempArr3 != undefined) {
              for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
                var tempElem3 = tempArr3[itQ3];
                var CG_A2Arr = tempElem3;
                if (CG_A2Arr.MFSectionCode == "1A") {
                  if (this.jsonService.checkProperty(CG_A2Arr, "EquityMFonSTTDtls")) {
                    if (this.jsonService.checkProperty(CG_A2Arr.EquityMFonSTTDtls, "CapgainonAssets")) {
                      CG_A2iei += CG_A2Arr.EquityMFonSTTDtls.CapgainonAssets;
                    }
                  }
                }
              }
            }
            CG_A2iei = CG_A2iei - STCG_DTAA_A2e_111A;
            var tempArr4 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
            if (tempArr4 != undefined) {
              for (let itQ4 = 0; itQ4 < tempArr4.length; itQ4++) {
                var tempElem4 = tempArr4[itQ4];
                var STCGDTAAArr = tempElem4;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || STCGDTAAArr.TaxRescertifiedFlag == "Y") && STCGDTAAArr.ItemNoincl == "A3a") {
                  if (this.jsonService.checkProperty(STCGDTAAArr, "DTAAamt")) {
                    STCG_DTAA_A3a += STCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_A3a = CG_A3a - STCG_DTAA_A3a;
            totals20p = CG_A2iei + CG_A3a;
            if (totals20p < 0) {
              totals20p = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_A3a  :",CG_A3a)
              totals20p = Math.min(BFLAST20P, totals20p);
              BFLAST20P = Math.max(0, BFLAST20P - totals20p);
            }
            //2.A7a"PTI"
            var tempArr5 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
            if (tempArr5 != undefined) {
              for (let itQ5 = 0; itQ5 < tempArr5.length; itQ5++) {
                var tempElem5 = tempArr5[itQ5];
                var STCGDTAAArr = tempElem5;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || STCGDTAAArr.TaxRescertifiedFlag == "Y") && STCGDTAAArr.ItemNoincl == "A7a_20%") {
                  if (this.jsonService.checkProperty(STCGDTAAArr, "DTAAamt")) {
                    STCG_DTAA_A7a += STCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_A7a = Math.max(0, this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.PassThrIncNatureSTCG20Per') - STCG_DTAA_A7a);
            if (CG_A7a < 0) {
              CG_A7a = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_A7a  :",CG_A7a)
              CG_A7a = Math.min(BFLAST20P, CG_A7a);
              BFLAST20P = Math.max(0, BFLAST20P - CG_A7a);
            }
            var STCG_DTAA_A2ei_111A = 0.0;
            var tempArr6 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.NRICgDTAA.NRIDTAADtls');
            if (tempArr6 != undefined) {
              for (let itQ6 = 0; itQ6 < tempArr6.length; itQ6++) {
                var tempElem6 = tempArr6[itQ6];
                var STCGDTAAArr = tempElem6;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || STCGDTAAArr.TaxRescertifiedFlag == "Y") && STCGDTAAArr.ItemNoincl == "A2e_115AD") {
                  if (this.jsonService.checkProperty(STCGDTAAArr, "DTAAamt")) {
                    STCG_DTAA_A2ei_111A += STCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            var tempArr7 = this.jsonService.getData('ScheduleCGFor23.ShortTermCapGainFor23.EquityMFonSTT');
            if (tempArr7 != undefined) {
              for (let itQ7 = 0; itQ7 < tempArr7.length; itQ7++) {
                var tempElem7 = tempArr7[itQ7];
                var CG_A2Arr = tempElem7;
                if (CG_A2Arr.MFSectionCode == "5AD1biip") {
                  if (this.jsonService.checkProperty(CG_A2Arr, "EquityMFonSTTDtls")) {
                    if (this.jsonService.checkProperty(CG_A2Arr.EquityMFonSTTDtls, "CapgainonAssets")) {
                      CG_A2iie += CG_A2Arr.EquityMFonSTTDtls.CapgainonAssets;
                    }
                  }
                }
              }
            }
            //3. A2iie"115AD(1)(b)(ii) 
            CG_A2iie = CG_A2iie - STCG_DTAA_A2ei_111A;
            if (CG_A2iie < 0) {
              CG_A2iie = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_A2iie  :",CG_A2iie)
              CG_A2iie = Math.min(BFLAST20P, CG_A2iie);
            }
            //------------------------------------------------
            //------------------------------------------------
            // start
            BFLA12_5P = this.jsonService.getData('ScheduleBFLA.LTCG12_5Per.IncBFLA.IncOfCurYrAfterSetOffBFLosses');
            //1. B3c - 112A
            var tempArr8 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr8 != undefined) {
              for (let itQ8 = 0; itQ8 < tempArr8.length; itQ8++) {
                var tempElem8 = tempArr8[itQ8];
                var LTCGDTAAArr = tempElem8;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B3c_112A") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B3c_112A12_5P += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B3c12_5 = CG_B3c12_5 - LTCG_DTAA_B3c_112A12_5P;
            if (CG_B3c12_5 < 0) {
              CG_B3c12_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B3c12_5  :",CG_B3c12_5)
              CG_B3c12_5 = Math.min(BFLA12_5P, CG_B3c12_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B3c12_5);
            }
            //2. B6c - 115AD(1)(iii) proviso
            var tempArr9 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr9 != undefined) {
              for (let itQ9 = 0; itQ9 < tempArr9.length; itQ9++) {
                var tempElem9 = tempArr9[itQ9];
                var LTCGDTAAArr = tempElem9;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B6c_115AD(1)(iii)_proviso") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B6c12_5P += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B6c12_5 = CG_B6c12_5 - LTCG_DTAA_B6c12_5P;
            if (CG_B6c12_5 < 0) {
              CG_B6c12_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B6c12_5  :",CG_B6c12_5)
              CG_B6c12_5 = Math.min(BFLA12_5P, CG_B6c12_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B6c12_5);
            }
            //3. B10a1 - PTI_112A_12.5%
            var tempArr10 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr10 != undefined) {
              for (let itQ10 = 0; itQ10 < tempArr10.length; itQ10++) {
                var tempElem10 = tempArr10[itQ10];
                var LTCGDTAAArr = tempElem10;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B10a1") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B10a1 += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B10a112_5 = CG_B10a112_5 - LTCG_DTAA_B10a1;
            if (CG_B10a112_5 < 0) {
              CG_B10a112_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B10a112_5  :",CG_B10a112_5)
              CG_B10a112_5 = Math.min(BFLA12_5P, CG_B10a112_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B10a112_5);
            }
            //4. B2ie - 112 Proviso_12.5%
            var tempArr11 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable');
            if (tempArr11 != undefined) {
              for (let itQ11 = 0; itQ11 < tempArr11.length; itQ11++) {
                var tempElem11 = tempArr11[itQ11];
                var CGB3Arr = tempElem11;
                if (CGB3Arr.Proviso112SectionCode == "22") {
                  if (this.jsonService.checkProperty(CGB3Arr, "Proviso112Applicabledtls")) {
                    if (this.jsonService.checkProperty(CGB3Arr.Proviso112Applicabledtls, "CapgainonAssets")) {
                      CG_B2ie += CGB3Arr.Proviso112Applicabledtls.CapgainonAssets;
                    }
                  }
                }
              }
            }
            var tempArr12 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr12 != undefined) {
              for (let itQ12 = 0; itQ12 < tempArr12.length; itQ12++) {
                var tempElem12 = tempArr12[itQ12];
                var LTCGDTAAArr = tempElem12;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B2e_112(1)") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B2ie += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B2ie = CG_B2ie - LTCG_DTAA_B2ie;
            if (CG_B2ie < 0) {
              CG_B2ie = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B2ie  :",CG_B2ie)
              CG_B2ie = Math.min(BFLA12_5P, CG_B2ie);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B2ie);
            }
            CG_B1e12_5 += this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.TotalLTCGImmblPrprty');
            var tempArr13 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr13 != undefined) {
              for (let itQ13 = 0; itQ13 < tempArr13.length; itQ13++) {
                var tempElem13 = tempArr13[itQ13];
                var LTCGDTAAArr = tempElem13;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B1g") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B1e += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B1e12_5 = CG_B1e12_5 - LTCG_DTAA_B1e;
            if (CG_B1e12_5 < 0) {
              CG_B1e12_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B1e12_5  :",CG_B1e12_5)
              CG_B1e12_5 = Math.min(BFLA12_5P, CG_B1e12_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B1e12_5);
            }
            //fmt.Println("\n dddddddddddddd       CG_B2ie  :",CG_B2ie)
            //6. B10a2 - PTI_other than 112A_12.5%
            var tempArr14 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr14 != undefined) {
              for (let itQ14 = 0; itQ14 < tempArr14.length; itQ14++) {
                var tempElem14 = tempArr14[itQ14];
                var LTCGDTAAArr = tempElem14;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B10a2") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B10a2 += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B10a212_5 = CG_B10a212_5 - LTCG_DTAA_B10a2;
            if (CG_B10a212_5 < 0) {
              CG_B10a212_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B10a212_5  :",CG_B10a212_5)
              CG_B10a212_5 = Math.min(BFLA12_5P, CG_B10a212_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B10a212_5);
            }
            //7. B7c - 115E(b)
            var tempArr15 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr15 != undefined) {
              for (let itQ15 = 0; itQ15 < tempArr15.length; itQ15++) {
                var tempElem15 = tempArr15[itQ15];
                var LTCGDTAAArr = tempElem15;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B7c") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B7c12_5 += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B7c12_5 = CG_B7c12_5 - LTCG_DTAA_B7c12_5;
            if (CG_B7c12_5 < 0) {
              CG_B7c12_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B7c12_5  :",CG_B7c12_5)
              CG_B7c12_5 = Math.min(BFLA12_5P, CG_B7c12_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B7c12_5);
            }
            //8. B5iiie - 115AD(1)(iii)
            var tempArr16 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls');
            if (tempArr16 != undefined) {
              for (let itQ16 = 0; itQ16 < tempArr16.length; itQ16++) {
                var tempElem16 = tempArr16[itQ16];
                var CGB5Arr = tempElem16;
                if (CGB5Arr.SectionCode == "5ADiii") {
                  if (this.jsonService.checkProperty(CGB5Arr, "CapgainonAssets")) {
                    CG_B5iiie12_5 += CGB5Arr.CapgainonAssets;
                  }
                }
              }
            }
            var LTCG_DTAA_B5e_115AD = 0;
            var tempArr17 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr17 != undefined) {
              for (let itQ17 = 0; itQ17 < tempArr17.length; itQ17++) {
                var tempElem17 = tempArr17[itQ17];
                var LTCGDTAAArr = tempElem17;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B5e_115AD") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B5e_115AD += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B5iiie12_5 = CG_B5iiie12_5 - LTCG_DTAA_B5e_115AD;
            if (CG_B5iiie12_5 < 0) {
              CG_B5iiie12_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B5iie12_5  :",CG_B5iie12_5)
              CG_B5iiie12_5 = Math.min(BFLA12_5P, CG_B5iiie12_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B5iiie12_5);
            }
            //9. B2iie - 115ACA(1)(a)
            var tempArr18 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.Proviso112Applicable');
            if (tempArr18 != undefined) {
              for (let itQ18 = 0; itQ18 < tempArr18.length; itQ18++) {
                var tempElem18 = tempArr18[itQ18];
                var CGB2Arr = tempElem18;
                if (CGB2Arr.Proviso112SectionCode == "5ACA1b") {
                  if (this.jsonService.checkProperty(CGB2Arr, "Proviso112Applicabledtls")) {
                    if (this.jsonService.checkProperty(CGB2Arr.Proviso112Applicabledtls, "CapgainonAssets")) {
                      CG_B2iie12_5 += CGB2Arr.Proviso112Applicabledtls.CapgainonAssets;
                    }
                  }
                }
              }
            }
            var tempArr19 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr19 != undefined) {
              for (let itQ19 = 0; itQ19 < tempArr19.length; itQ19++) {
                var tempElem19 = tempArr19[itQ19];
                var LTCGDTAAArr = tempElem19;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B2e_115ACA") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B2iie_115ACA += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B2iie12_5 = CG_B2iie12_5 - LTCG_DTAA_B2iie_115ACA;
            if (CG_B2iie12_5 < 0) {
              CG_B2iie12_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B2iie12_5  :",CG_B2iie12_5)
              CG_B2iie12_5 = Math.min(BFLA12_5P, CG_B2iie12_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B2iie12_5);
            }
            //10. B5iie - 115AC(1)(c )
            var tempArr20 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls');
            if (tempArr20 != undefined) {
              for (let itQ20 = 0; itQ20 < tempArr20.length; itQ20++) {
                var tempElem20 = tempArr20[itQ20];
                var CGB5Arr = tempElem20;
                if (CGB5Arr.SectionCode == "5AC1c") {
                  if (this.jsonService.checkProperty(CGB5Arr, "CapgainonAssets")) {
                    CG_B5iie12_5 += CGB5Arr.CapgainonAssets;
                  }
                }
              }
            }
            var tempArr21 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr21 != undefined) {
              for (let itQ21 = 0; itQ21 < tempArr21.length; itQ21++) {
                var tempElem21 = tempArr21[itQ21];
                var LTCGDTAAArr = tempElem21;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B5e_115AC") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B5e_115AC += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B5iie12_5 = CG_B5iie12_5 - LTCG_DTAA_B5e_115AC;
            if (CG_B5iie12_5 < 0) {
              CG_B5iie12_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B5iie12_5  :",CG_B5iie12_5)
              CG_B5iie12_5 = Math.min(BFLA12_5P, CG_B5iie12_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B5iie12_5);
            }
            //11. B5ie - 112(1)(c )
            var tempArr22 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRIOnSec112and115.NRIOnSec112and115Dtls');
            if (tempArr22 != undefined) {
              for (let itQ22 = 0; itQ22 < tempArr22.length; itQ22++) {
                var tempElem22 = tempArr22[itQ22];
                var CGB5Arr = tempElem22;
                if (CGB5Arr.SectionCode == "21ciii") {
                  if (this.jsonService.checkProperty(CGB5Arr, "CapgainonAssets")) {
                    CG_B5ie12_5 += CGB5Arr.CapgainonAssets;
                  }
                }
              }
            }
            var tempArr23 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr23 != undefined) {
              for (let itQ23 = 0; itQ23 < tempArr23.length; itQ23++) {
                var tempElem23 = tempArr23[itQ23];
                var LTCGDTAAArr = tempElem23;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B5e_112(1)(c)") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B5ie12_5_112C += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B5ie12_5 = CG_B5ie12_5 - LTCG_DTAA_B5ie12_5_112C;
            if (CG_B5ie12_5 < 0) {
              CG_B5ie12_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B5ie12_5  :",CG_B5ie12_5)
              //fmt.Println("\n dddddddddddddd       BFLA12_5P  :",BFLA12_5P)
              CG_B5ie12_5 = Math.min(BFLA12_5P, CG_B5ie12_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B5ie12_5);
            }
            //CG_B5ie12_5 = Math.max(0,BFLA12_5P) 
            //12. B1e, B4c, B8e, B9 - 112
            //fmt.Println("\n dddddddddddddd       CG_B1e  :",CG_B1e)
            var tempArr24 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr24 != undefined) {
              for (let itQ24 = 0; itQ24 < tempArr24.length; itQ24++) {
                var tempElem24 = tempArr24[itQ24];
                var LTCGDTAAArr = tempElem24;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B4ciii") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B4ciii += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B4c12_5 = CG_B4c12_5 - LTCG_DTAA_B4ciii;
            if (CG_B4c12_5 < 0) {
              CG_B4c12_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B4c12_5  :",CG_B4c12_5)
              CG_B4c12_5 = Math.min(BFLA12_5P, CG_B4c12_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B4c12_5);
            }
            //fmt.Println("\n dddddddddddddd       CG_B4c  :",CG_B4c)
            var tempArr25 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr25 != undefined) {
              for (let itQ25 = 0; itQ25 < tempArr25.length; itQ25++) {
                var tempElem25 = tempArr25[itQ25];
                var LTCGDTAAArr = tempElem25;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B8e") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B8e12_5 += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B8e12_5 = CG_B8e12_5 - LTCG_DTAA_B8e12_5;
            if (CG_B8e12_5 < 0) {
              CG_B8e12_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B8e12_5  :",CG_B8e12_5)
              CG_B8e12_5 = Math.min(BFLA12_5P, CG_B8e12_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B8e12_5);
            }
            //fmt.Println("\n dddddddddddddd       CG_B8e  :",CG_B8e)
            var tempArr26 = this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.NRICgDTAA.NRIDTAADtls');
            if (tempArr26 != undefined) {
              for (let itQ26 = 0; itQ26 < tempArr26.length; itQ26++) {
                var tempElem26 = tempArr26[itQ26];
                var LTCGDTAAArr = tempElem26;
                if ((this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || LTCGDTAAArr.TaxRescertifiedFlag == "Y") && LTCGDTAAArr.ItemNoincl == "B9") {
                  if (this.jsonService.checkProperty(LTCGDTAAArr, "DTAAamt")) {
                    LTCG_DTAA_B9_12_5 += LTCGDTAAArr.DTAAamt;
                  }
                }
              }
            }
            CG_B9e12_5 = CG_B9e12_5 - LTCG_DTAA_B9_12_5;
            if (CG_B9e12_5 < 0) {
              CG_B9e12_5 = 0;
            } else {
              //fmt.Println("\n dddddddddddddd       CG_B9e12_5  :",CG_B9e12_5)
              CG_B9e12_5 = Math.min(BFLA12_5P, CG_B9e12_5);
              BFLA12_5P = Math.max(0, BFLA12_5P - CG_B9e12_5);
            }
            total12_5p = CG_B1e12_5 + CG_B4c12_5 + CG_B8e12_5 + CG_B9e12_5;
            total12_5p = Math.max(0, total12_5p);
            switch (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode')) {
              case "1A":
                sum = totals20p;
                break;
              case "5AD1biip":
                sum = CG_A2iie;
                break;
              case "21":
                sum = total12_5p;
                break;
              case "22":
                sum = CG_B2ie;
                break;
              case "21ciii":
                sum = CG_B5ie12_5;
                break;
              case "2A":
                sum = CG_B3c12_5;
                break;
              case "5AC1c":
                sum = CG_B5iie12_5;
                break;
              case "5ACA1b":
                sum = CG_B2iie12_5;
                break;
              case "5ADii":
                sum = CG_A4e;
                break;
              case "5ADiiiP":
                sum = CG_B6c12_5;
                break;
              //	case "5Eacg":
              //	sum = CG_B8f12_5
              // break
              case "5Eb":
                sum = CG_B7c12_5;
                break;
              case "5ADiii":
                sum = CG_B5iiie12_5;
                break;
              case "PTI_STCG20P":
                sum = CG_A7a;
                break;
              case "PTI_STCG30P":
                sum = CG_A7b;
                break;
              case "PTI_LTCG12_5P112A":
                sum = CG_B10a112_5;
                break;
              case "PTI_LTCG12_5P":
                sum = CG_B10a212_5;
                break;
            }
            sum = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(Math.max(0, sum), 0);
            return sum;
          }
        }
        if (!(SISecCode == "1A" || SISecCode == "5AD1biip" || SISecCode == "21" || SISecCode == "22" || SISecCode == "21ciii" || SISecCode == "2A" || SISecCode == "5AC1c" || SISecCode == "5ACA1b" || SISecCode == "5ADii" || SISecCode == "5ADiiiP" || SISecCode == "5Eb" || SISecCode == "5ADiii" || SISecCode == "PTI_STCG20P" || SISecCode == "PTI_STCG30P" || SISecCode == "PTI_LTCG12_5P112A" || SISecCode == "PTI_LTCG12_5P")) {
          switch (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode')) {
            case "1":
              sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.TaxAccumulatedBalRecPF.TotalIncomeBenefit');
              break;
            case "DTAASTCG":
              var BFLA_3vi = this.jsonService.getData('ScheduleBFLA.STCGDTAARate.IncBFLA.IncOfCurYrAfterSetOffBFLosses');
              sum = BFLA_3vi;
              break;
            case "DTAALTCG":
              var BFLA_3ix = this.jsonService.getData('ScheduleBFLA.LTCGDTAARate.IncBFLA.IncOfCurYrAfterSetOffBFLosses');
              sum = BFLA_3ix;
              break;
            case "DTAAOS":
              var OS_2f = this.jsonService.getData('ScheduleBFLA.IncOSDTAA.IncBFLA.IncOfCurYrAfterSetOffBFLosses');
              sum = OS_2f;
              break;
            case "5BBH":
              var CG_C2 = this.jsonService.getData('ScheduleCGFor23.IncmFromVDATrnsf');
              sum = CG_C2;
              break;
            case "5BB":
              var OS_2a = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.LtryPzzlChrgblUs115BB');
              var OS_2f_5BB = 0.0;
              sum = OS_2a;
              var tempArr27 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
              if (tempArr27 != undefined) {
                for (let itQ27 = 0; itQ27 < tempArr27.length; itQ27++) {
                  var tempElem27 = tempArr27[itQ27];
                  var arrOS2f = tempElem27;
                  if (arrOS2f.ItemNoincl == "5BB") {
                    if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arrOS2f.TaxRescertifiedFlag == "Y") {
                      if (this.jsonService.checkProperty(arrOS2f, "DTAAamt")) {
                        OS_2f_5BB += arrOS2f.DTAAamt;
                      }
                    }
                  }
                }
              }
              sum = OS_2a - OS_2f_5BB;
              break;
            case "5BBJ":
              var OS_2a = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChrgblUs115BBJ');
              var OS_2f_5BBJ = 0.0;
              sum = OS_2a;
              var tempArr28 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
              if (tempArr28 != undefined) {
                for (let itQ28 = 0; itQ28 < tempArr28.length; itQ28++) {
                  var tempElem28 = tempArr28[itQ28];
                  var arrOS2f = tempElem28;
                  if (arrOS2f.ItemNoincl == "5BBJ") {
                    if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arrOS2f.TaxRescertifiedFlag == "Y") {
                      if (this.jsonService.checkProperty(arrOS2f, "DTAAamt")) {
                        OS_2f_5BBJ += arrOS2f.DTAAamt;
                      }
                    }
                  }
                }
              }
              sum = OS_2a - OS_2f_5BBJ;
              break;
            case "5BBE":
              var OS_2b = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChrgblUs115BBE');
              sum = OS_2b;
              break;
            default:
              var OS2d = 0.0;
              var OS2e = 0.0;
              var OS2f = 0.0;
              var tempArr29 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.OthersGrossDtls');
              if (tempArr29 != undefined) {
                for (let itQ29 = 0; itQ29 < tempArr29.length; itQ29++) {
                  var tempElem29 = tempArr29[itQ29];
                  var arrOS2d = tempElem29;
                  if (arrOS2d.SourceDescription == this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode')) {
                    if (this.jsonService.checkProperty(arrOS2d, "SourceAmount")) {
                      OS2d += arrOS2d.SourceAmount;
                    }
                  }
                }
              }
              var tempArr30 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.PTIOthersGrossDtls');
              if (tempArr30 != undefined) {
                for (let itQ30 = 0; itQ30 < tempArr30.length; itQ30++) {
                  var tempElem30 = tempArr30[itQ30];
                  var arrOS2e = tempElem30;
                  if (arrOS2e.SourceDescription == this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode')) {
                    if (this.jsonService.checkProperty(arrOS2e, "SourceAmount")) {
                      OS2e += arrOS2e.SourceAmount;
                    }
                  }
                }
              }
              var tempArr31 = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IncChargblSplRateOS.NRIOsDTAA.NRIDTAADtlsSchOS');
              if (tempArr31 != undefined) {
                for (let itQ31 = 0; itQ31 < tempArr31.length; itQ31++) {
                  var tempElem31 = tempArr31[itQ31];
                  var arrOS2f = tempElem31;
                  if (arrOS2f.ItemNoincl == this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode')) {
                    if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') != "NRI" || arrOS2f.TaxRescertifiedFlag == "Y") {
                      if (this.jsonService.checkProperty(arrOS2f, "DTAAamt")) {
                        OS2f += arrOS2f.DTAAamt;
                      }
                    }
                  }
                }
              }
              sum = OS2d + OS2e - OS2f;
          }
          sum = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(Math.max(0, sum), 0);
          //fmt.Println("\n dddddddddddddd       sum  :",sum)
          return sum;
        }
      },
"ScheduleSI.SplCodeRateTax.SplRateIncTax": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        var amount = 0.0;
        var rate = 0.0;
        var excess = 0.0;
        var adj = 0.0;
        var seccode = this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode');
        var percent = this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SplRatePercent');
        if (seccode != "DTAAOS" && seccode != "DTAASTCG" && seccode != "DTAALTCG" && seccode != "21" && seccode != "PTI_LTCG12_5P112A" && seccode != "2A" && seccode != "5ADiiiP") {
          if (seccode == "1") {
            sum = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.TaxAccumulatedBalRecPF.TotalTaxBenefit');
            return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
          } else {
            sum = 0.0;
            sum = percent * this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.ScheduleSI_TE9') / 100.0;
            return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
          }
        } else if (seccode == "21") {
          sum = 0.0;
          amount = 0.0;
          rate = 0.0;
          amount = this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.ScheduleSI_TE9');
          sum = percent * amount / 100.0;
          rate = Math.max(sum - this.jsonService.getData('ScheduleCGFor23.LongTermCapGain23.SaleofLandBuild.TotalExcessTax'), 0);
          return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(rate, 0);
        } else if (seccode == "PTI_LTCG12_5P112A" || seccode == "2A") {
          var exemption112 = 125000;
          adj = 0.0;
          sum = 0.0;
          amount = 0.0;
          rate = 0.0;
          if (seccode == "2A") {
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.ScheduleSI_TE9') - exemption112, 0);
            rate = percent * amount / 100.0;
            return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(rate, 0);
          } else if (seccode == "PTI_LTCG12_5P112A") {
            var tempArr1 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
            if (tempArr1 != undefined) {
              for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
                var tempElem1 = tempArr1[itQ1];
                var arr = tempElem1;
                if (arr.SecCode == "2A") {
                  if (this.jsonService.checkProperty(arr, "ScheduleSI_TE9")) {
                    sum += arr.ScheduleSI_TE9;
                  }
                }
              }
            }
            adj = Math.max(exemption112 - sum, 0);
            amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.ScheduleSI_TE9') - adj, 0);
            rate = percent * amount / 100.0;
            return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(rate, 0);
          }
        } else if (seccode == "5ADiiiP") {
          var exemption115 = 125000;
          adj = 0.0;
          sum = 0.0;
          amount = 0.0;
          rate = 0.0;
          amount = Math.max(this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.ScheduleSI_TE9') - exemption115, 0);
          rate = percent * amount / 100.0;
          return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(rate, 0);
        }
      },
"ScheduleSI.SplCodeRateTax.SplRatePercent": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "1") {
          sum = 1;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "DTAAOS") {
          sum = 1;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "1A") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "21") {
          sum = 12.5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "22") {
          sum = 12.5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "2A") {
          sum = 12.50;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "21ciii") {
          sum = 12.5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5BB") {
          sum = 30;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5ADii") {
          sum = 30;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5AD1biip") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5A1ai") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5A1aii") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5A1aiia") {
          sum = 5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5A1aiiaa") {
          sum = 5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5A1aiiaa2P") {
          sum = 9;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5A1aiiab") {
          sum = 5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5A1aiiac") {
          sum = 5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5A1aiii") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5A1bA") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5AC1ab") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5AC1c") {
          sum = 12.5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5ACA1a") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5ACA1b") {
          sum = 12.50;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5AD1i") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5AD1iP") {
          sum = 5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5ADiii") {
          sum = 12.50;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5ADiiiP") {
          sum = 12.50;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5BBA") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5BBE") {
          sum = 60;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5BBF") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5BBG") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5Ea") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5Eb") {
          sum = 12.5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "DTAASTCG") {
          sum = 1;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "DTAALTCG") {
          sum = 1;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_STCG20P") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_STCG30P") {
          sum = 30;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_LTCG12_5P112A") {
          sum = 12.50;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_LTCG12_5P") {
          sum = 12.50;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5A1ai") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5A1aii") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5A1aiia") {
          sum = 5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5A1aiiaa") {
          sum = 5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5A1aiiab") {
          sum = 5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5A1aiiac") {
          sum = 5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5A1aiii") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5A1bA") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5AC1ab") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5A1aiiaa2P") {
          sum = 9;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5ACA1a") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5AD1i") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5AD1iP") {
          sum = 5;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5BBA") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5BBF") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5BBG") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5A1aiiaaP") {
          sum = 4;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5A1aiiaaP") {
          sum = 4;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5AD1iDiv") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5AD1iDiv") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5AC1abD") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5AC1abD") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5Ea") {
          sum = 20;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5BBH") {
          sum = 30;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5A1aA") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "PTI_5A1aA") {
          sum = 10;
        } else if (this.jsonService.getData('ScheduleSI.SplCodeRateTax.' + selfIndex.toString() + '.SecCode') == "5BBJ") {
          sum = 30;
        }
        return sum;
      },
"ScheduleSI.TotSplRateInc": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "SplRateInc")) {
              sum += tempElem1.SplRateInc;
            }
          }
        }
        return sum;
      },
"ScheduleSI.TotSplRateIncTax": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleSI.SplCodeRateTax');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "SplRateIncTax")) {
              sum += tempElem1.SplRateIncTax;
            }
          }
        }
        return sum;
      },
"ScheduleTCS.TCS.AmtCarriedFwd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.BroughtFwdTDSAmt');
        sum += this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.TCSCurrFYDtls.TCSAmtCollSpouseOrOthrHand');
        sum += this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.TCSCurrFYDtls.TCSAmtCollOwnHand');
        sum -= this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.TCSClaimedThisYearDtls.TCSAmtCollOwnHand');
        sum -= this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.TCSClaimedThisYearDtls.TCSAmtCollSpouseOrOthrHand');
        return sum;
      },
"ScheduleTCS.TCS.PANOfSpouseOrOthrPrsn": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.TCSCreditOwner') == "2") {} else {
          return "";
        }
      },
"ScheduleTCS.TCS.TCSClaimedThisYearDtls.PANOfSpouseOrOthrPrsn": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.TCSCreditOwner') == "2") {
          return "";
        } else {}
      },
"ScheduleTCS.TCS.TCSClaimedThisYearDtls.TCSAmtCollSpouseOrOthrHand": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.TCSCreditOwner') == "2") {
          return 0;
        } else {}
      },
"ScheduleTCS.TCS.TCSCurrFYDtls.TCSAmtCollOwnHand": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.TCSCreditOwner') == "2" || this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.BroughtFwdTDSAmt') > 0 || this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.DeductedYr') > 0) {
          return 0;
        } else {}
      },
"ScheduleTCS.TCS.TCSCurrFYDtls.TCSAmtCollSpouseOrOthrHand": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.TCSCreditOwner') == "1" || this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.BroughtFwdTDSAmt') > 0 || this.jsonService.getData('ScheduleTCS.TCS.' + selfIndex.toString() + '.DeductedYr') > 0) {
          return 0;
        } else {}
      },
"ScheduleTCS.TotalSchTCS": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleTCS.TCS');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TCSClaimedThisYearDtls")) {
              if (this.jsonService.checkProperty(tempElem1.TCSClaimedThisYearDtls, "TCSAmtCollOwnHand")) {
                sum += tempElem1.TCSClaimedThisYearDtls.TCSAmtCollOwnHand;
              }
            }
          }
        }
        return sum;
      },
"ScheduleTDS1.TotalTDSonSalaries": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleTDS1.TDSonSalary');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TotalTDSSal")) {
              sum += tempElem1.TotalTDSSal;
            }
          }
        }
        return sum;
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.AadhaarOfOtherPerson": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {} else {
          return "";
        }
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.AmtCarriedFwd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.BroughtFwdTDSAmt');
        sum += this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TaxDeductCreditDtls.TaxDeductedOwnHands');
        sum += this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TaxDeductCreditDtls.TaxDeductedTDS');
        sum -= this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TaxDeductCreditDtls.TaxClaimedOwnHands');
        sum -= this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TaxDeductCreditDtls.TaxClaimedTDS');
        return Math.max(0, sum);
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.GrossAmount": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TaxDeductCreditDtls.TaxClaimedOwnHands') > 0) {} else {
          return 0;
        }
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.HeadOfIncome": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TaxDeductCreditDtls.TaxClaimedOwnHands') > 0) {} else {
          return "";
        }
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.PANofOtherPerson": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {} else {
          return "";
        }
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.TDSCreditName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('TaxPaid.TaxPaid_TE1') == "M") {
          if (this.jsonService.getData('TaxPaid.TaxPaid_TE2') == "true" || this.jsonService.getData('TaxPaid.TaxPaid_TE3') == "true" || this.jsonService.getData('TaxPaid.TaxPaid_TE4') == "true") {
            return "S";
          }
          if (this.jsonService.getData('TaxPaid.TaxPaid_TE5') == "true" || this.jsonService.getData('TaxPaid.TaxPaid_TE6') == "true") {
            return "O";
          }
        }
        //this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.'+selfIndex.toString()+'.TANOfDeductor')
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.TaxDeductCreditDtls.SpouseOthPrsnAadhaar": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {
          return "";
        } else {}
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.TaxDeductCreditDtls.TaxClaimedIncome": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {
          return 0;
        } else {}
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.TaxDeductCreditDtls.TaxClaimedSpouseOthPrsnPAN": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {
          return "";
        } else {}
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.TaxDeductCreditDtls.TaxClaimedTDS": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {
          return 0;
        } else {}
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.TaxDeductCreditDtls.TaxDeductedIncome": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TDSCreditName') == "S" || this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.BroughtFwdTDSAmt') > 0 || this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.DeductedYr') > 0) {
          return 0;
        }
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.TaxDeductCreditDtls.TaxDeductedOwnHands": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TDSCreditName') == "O" || this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.BroughtFwdTDSAmt') > 0 || this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.DeductedYr') > 0) {
          return 0;
        } else {}
      },
"ScheduleTDS2.TDSOthThanSalaryDtls.TaxDeductCreditDtls.TaxDeductedTDS": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.TDSCreditName') == "S" || this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.BroughtFwdTDSAmt') > 0 || this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls.' + selfIndex.toString() + '.DeductedYr') > 0) {
          return 0;
        } else {}
      },
"ScheduleTDS2.TotalTDSonOthThanSals": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleTDS2.TDSOthThanSalaryDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TaxDeductCreditDtls")) {
              if (this.jsonService.checkProperty(tempElem1.TaxDeductCreditDtls, "TaxClaimedOwnHands")) {
                sum += tempElem1.TaxDeductCreditDtls.TaxClaimedOwnHands;
              }
            }
          }
        }
        return sum;
      },
"ScheduleTDS3.TDS3onOthThanSalDtls.AadhaarOfOtherPerson": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {} else {
          return "";
        }
      },
"ScheduleTDS3.TDS3onOthThanSalDtls.AmtCarriedFwd": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum += this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.BroughtFwdTDSAmt');
        sum += this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TaxDeductCreditDtls.TaxDeductedOwnHands');
        sum += this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TaxDeductCreditDtls.TaxDeductedTDS');
        sum -= this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TaxDeductCreditDtls.TaxClaimedOwnHands');
        sum -= this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TaxDeductCreditDtls.TaxClaimedTDS');
        return sum;
      },
"ScheduleTDS3.TDS3onOthThanSalDtls.PANofOtherPerson": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {} else {
          return "";
        }
      },
"ScheduleTDS3.TDS3onOthThanSalDtls.TaxDeductCreditDtls.SpouseOthPrsnAadhaar": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {
          return "";
        } else {}
      },
"ScheduleTDS3.TDS3onOthThanSalDtls.TaxDeductCreditDtls.TaxClaimedIncome": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {
          return 0;
        } else {}
      },
"ScheduleTDS3.TDS3onOthThanSalDtls.TaxDeductCreditDtls.TaxClaimedSpouseOthPrsnPAN": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {
          return "";
        } else {}
      },
"ScheduleTDS3.TDS3onOthThanSalDtls.TaxDeductCreditDtls.TaxClaimedTDS": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TDSCreditName') == "O") {
          return 0;
        } else {}
      },
"ScheduleTDS3.TDS3onOthThanSalDtls.TaxDeductCreditDtls.TaxDeductedIncome": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TDSCreditName') == "S" || this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.BroughtFwdTDSAmt') > 0 || this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.DeductedYr') > 0) {
          return 0;
        } else {}
      },
"ScheduleTDS3.TDS3onOthThanSalDtls.TaxDeductCreditDtls.TaxDeductedOwnHands": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TDSCreditName') == "O" || this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.BroughtFwdTDSAmt') > 0 || this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.DeductedYr') > 0) {
          return 0;
        } else {}
      },
"ScheduleTDS3.TDS3onOthThanSalDtls.TaxDeductCreditDtls.TaxDeductedTDS": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.TDSCreditName') == "S" || this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.BroughtFwdTDSAmt') > 0 || this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls.' + selfIndex.toString() + '.DeductedYr') > 0) {
          return 0;
        } else {}
      },
"ScheduleTDS3.TotalTDS3OnOthThanSal": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleTDS3.TDS3onOthThanSalDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TaxDeductCreditDtls")) {
              if (this.jsonService.checkProperty(tempElem1.TaxDeductCreditDtls, "TaxClaimedOwnHands")) {
                sum += tempElem1.TaxDeductCreditDtls.TaxClaimedOwnHands;
              }
            }
          }
        }
        return sum;
      },
"ScheduleTR1.ScheduleTR": elem => {
        //var tempArray = createNewArray()
        var tempArr1 = this.jsonService.getData('ScheduleFSI.ScheduleFSIDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arrFSI = tempElem1;
            //append(tempArray,[CountryCodeExcludingIndia,arrFSI.CountryCodeExcludingIndia,CountryName,arrFSI.CountryName,TaxIdentificationNo,arrFSI.TaxIdentificationNo,TaxPaidOutsideIndia,arrFSI.TotalCountryWise.TaxPaidOutsideInd,TaxReliefOutsideIndia,arrFSI.TotalCountryWise.TaxReliefinInd])
          }
        }
        //return tempArray
      },
"ScheduleTR1.ScheduleTR.CountryName": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        return this.jsonService.getSpecialEnumValue("country", this.jsonService.getData('ScheduleTR1.ScheduleTR.' + selfIndex.toString() + '.CountryCodeExcludingIndia'));
      },
"ScheduleTR1.ScheduleTR.ReliefClaimedUsSection": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var TR_Country = this.jsonService.getData('ScheduleTR1.ScheduleTR.' + selfIndex.toString() + '.CountryCodeExcludingIndia');
        var Section = this.jsonService.getSpecialEnumValue("trDTAA", TR_Country);
        if (!this.jsonService.globalVariables.get("import_TR_DTAA_" + TR_Country)) {
          this.jsonService.globalVariables.set("import_TR_DTAA_" + TR_Country, true);
          if (elem.value != Section && elem.value != "") {
            this.jsonService.globalVariables.set("TR_U_DTAA_" + TR_Country, true);
            this.jsonService.globalVariables.set("TR_C_DTAA_" + TR_Country, elem.value);
            this.jsonService.globalVariables.set("TR_O_DTAA_" + TR_Country, Section);
            return;
          }
        }
        if (this.jsonService.globalVariables.get("TR_U_DTAA_" + TR_Country)) {
          if (Section != this.jsonService.globalVariables.get("TR_O_DTAA_" + TR_Country)) {
            this.jsonService.globalVariables.set("TR_U_DTAA_" + TR_Country, false);
            this.jsonService.globalVariables.set("TR_O_DTAA_" + TR_Country, Section);
            return Section;
          } else {
            return this.jsonService.globalVariables.get("TR_C_DTAA_" + TR_Country);
          }
        }
        this.jsonService.globalVariables.set("TR_O_DTAA_" + TR_Country, Section);
        return Section;
      },
"ScheduleTR1.TaxReliefOutsideIndiaDTAA": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleTR1.ScheduleTR');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (arr.ReliefClaimedUsSection == "90" || arr.ReliefClaimedUsSection == "90A") {
              if (this.jsonService.checkProperty(arr, "TaxReliefOutsideIndia")) {
                sum += arr.TaxReliefOutsideIndia;
              }
            }
          }
        }
        return sum;
      },
"ScheduleTR1.TaxReliefOutsideIndiaNotDTAA": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleTR1.ScheduleTR');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (arr.ReliefClaimedUsSection == "91") {
              if (this.jsonService.checkProperty(arr, "TaxReliefOutsideIndia")) {
                sum += arr.TaxReliefOutsideIndia;
              }
            }
          }
        }
        return sum;
      },
"ScheduleTR1.TotalTaxPaidOutsideIndia": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleTR1.ScheduleTR');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TaxPaidOutsideIndia")) {
              sum += tempElem1.TaxPaidOutsideIndia;
            }
          }
        }
        return sum;
      },
"ScheduleTR1.TotalTaxReliefOutsideIndia": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleTR1.ScheduleTR');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "TaxReliefOutsideIndia")) {
              sum += tempElem1.TaxReliefOutsideIndia;
            }
          }
        }
        return sum;
      },
"ScheduleVDA.ScheduleVDADtls.HeadUndIncTaxed": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        if (this.jsonService.getData('ScheduleVDA.ScheduleVDADtls.' + selfIndex.toString() + '.DateofAcquisition') != "" || this.jsonService.getData('ScheduleVDA.ScheduleVDADtls.' + selfIndex.toString() + '.DateofTransfer') != "" || this.jsonService.getData('ScheduleVDA.ScheduleVDADtls.' + selfIndex.toString() + '.AcquisitionCost') != 0 || this.jsonService.getData('ScheduleVDA.ScheduleVDADtls.' + selfIndex.toString() + '.ConsidReceived') != 0) {
          return "CG";
        } else {
          return "";
        }
      },
"ScheduleVDA.ScheduleVDADtls.IncomeFromVDA": elem => {
        const reg = /(.*)\.(\d+)(\.|$)/;
        var parentArrayObject;
        var selfIndexMap = [];
        var selfIndex = 0;
        var outList = elem.name.match(reg);
        if (outList != null) {
          for (let i = 0; outList != null; i++) {
            selfIndexMap.push([outList[1], parseInt(outList[2])]);
            outList = outList[1].match(reg);
          }
          if (selfIndexMap.length != 0) {
            selfIndex = selfIndexMap[selfIndexMap.length - 1][1];
            parentArrayObject = this.jsonService.getData(selfIndexMap[0][0] + "." + selfIndexMap[0][1].toString());
          }
        }
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('ScheduleVDA.ScheduleVDADtls.' + selfIndex.toString() + '.ConsidReceived') - this.jsonService.getData('ScheduleVDA.ScheduleVDADtls.' + selfIndex.toString() + '.AcquisitionCost'));
        return sum;
      },
"ScheduleVDA.TotIncCapGain": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('ScheduleVDA.ScheduleVDADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var Element = tempElem1;
            if (Element.HeadUndIncTaxed == "CG") {
              if (this.jsonService.checkProperty(Element, "IncomeFromVDA")) {
                sum += Element.IncomeFromVDA;
              }
            }
          }
        }
        return sum;
      },
"ScheduleVIA.DeductUndChapVIA.AnyOthSec80CCH": elem => {
        var sum = 0.0;
        var CGOVflag = false;
        var tempArr1 = this.jsonService.getData('ScheduleS.Salaries');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var el = tempElem1;
            if (el.NatureOfEmployment == "CGOV") {
              CGOVflag = true;
              break;
            }
          }
        }
        var amtCCH = 0.0;
        var amt80CCH = 0.0;
        var tempArr2 = this.jsonService.getData('ScheduleS.Salaries');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var outerEl = tempElem2;
            var tempArr3 = [];
            if (this.jsonService.checkProperty(outerEl, "Salarys")) {
              if (this.jsonService.checkProperty(outerEl.Salarys, "NatureOfSalary")) {
                if (this.jsonService.checkProperty(outerEl.Salarys.NatureOfSalary, "OthersIncDtls")) {
                  tempArr3 = outerEl.Salarys.NatureOfSalary.OthersIncDtls;
                }
              }
            }
            if (tempArr3 != undefined) {
              for (let itQ3 = 0; itQ3 < tempArr3.length; itQ3++) {
                let tempElem3 = tempArr3[itQ3];
                if (this.jsonService.checkProperty(outerEl, "Salarys")) {
                  if (this.jsonService.checkProperty(outerEl.Salarys, "NatureOfSalary")) {
                    if (this.jsonService.checkProperty(outerEl.Salarys.NatureOfSalary, "OthersIncDtls")) {
                      var innerEl = tempElem3;
                    }
                  }
                }
                if (innerEl.NatureDesc != "17") {
                  if (this.jsonService.checkProperty(innerEl, "OthAmount")) {
                    amtCCH += innerEl.OthAmount;
                  }
                } else {
                  if (this.jsonService.checkProperty(innerEl, "OthAmount")) {
                    amt80CCH += innerEl.OthAmount;
                  }
                }
              }
            }
          }
        }
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB') >= "1999-03-31" && this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB') <= "2009-04-01" && CGOVflag) {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
            sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.AnyOthSec80CCH'), 0.6 * amtCCH);
            if (sum > 288000) {
              return 288000;
            } else {
              return sum;
            }
          } else if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
            sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.AnyOthSec80CCH'), amt80CCH);
            if (sum > 288000) {
              return 288000;
            } else {
              return sum;
            }
          }
        }
        return sum;
      },
"ScheduleVIA.DeductUndChapVIA.Section80C": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if ((this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H" || this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I") && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          flagAvail = true;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80C'), Math.min(150000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome'))));
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80CCC": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          flagAvail = true;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCC'), Math.min(150000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome'))) - this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80C'));
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80CCD1B": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          flagAvail = true;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCD1B'), 50000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80CCDEmployeeOrSE": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          flagAvail = true;
        }
        if (flagAvail) {
          var base = 0.0;
          var flagPensioners = false;
          var basic_DA = 0.0;
          var flagSalfilled = false;
          var tempArr1 = this.jsonService.getData('ScheduleS.Salaries');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arr = tempElem1;
              if (arr.NameOfEmployer != "") {
                flagSalfilled = true;
              }
              if (arr.NatureOfEmployment == "PE" || arr.NatureOfEmployment == "PESG" || arr.NatureOfEmployment == "PEPS" || arr.NatureOfEmployment == "PEO") {
                flagPensioners = true;
                break;
              }
              var tempArr2 = [];
              if (this.jsonService.checkProperty(arr, "Salarys")) {
                if (this.jsonService.checkProperty(arr.Salarys, "NatureOfSalary")) {
                  if (this.jsonService.checkProperty(arr.Salarys.NatureOfSalary, "OthersIncDtls")) {
                    tempArr2 = arr.Salarys.NatureOfSalary.OthersIncDtls;
                  }
                }
              }
              if (tempArr2 != undefined) {
                for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
                  let tempElem2 = tempArr2[itQ2];
                  if (this.jsonService.checkProperty(arr, "Salarys")) {
                    if (this.jsonService.checkProperty(arr.Salarys, "NatureOfSalary")) {
                      if (this.jsonService.checkProperty(arr.Salarys.NatureOfSalary, "OthersIncDtls")) {
                        var arr2 = tempElem2;
                      }
                    }
                  }
                  if (arr2.NatureDesc == "1" || arr2.NatureDesc == "2") {
                    if (this.jsonService.checkProperty(arr2, "OthAmount")) {
                      basic_DA += arr2.OthAmount;
                    }
                  }
                }
              }
            }
          }
          if (flagPensioners) {
            base = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCDEmployeeOrSE'), Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')) * 0.2);
          } else {
            if (flagSalfilled) {
              base = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCDEmployeeOrSE'), 0.1 * basic_DA);
            } else {
              base = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCDEmployeeOrSE'), Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')) * 0.2);
            }
          }
          sum = Math.min(base, Math.min(150000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome'))) - this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80C') - this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCC'));
          return Math.round(sum);
        } else {
          return Math.round(sum);
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80CCDEmployer": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I") {
          flagAvail = true;
        }
        if (flagAvail) {
          var base = 0.0;
          var basic_DA = 0.0;
          var flagOne_CG_SG = false;
          var count = 0;
          var tempArr1 = this.jsonService.getData('ScheduleS.Salaries');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arr = tempElem1;
              if (arr.NatureOfEmployment == "CGOV" || arr.NatureOfEmployment == "SGOV") {
                flagOne_CG_SG = true;
              }
              if (arr.NatureOfEmployment == "CGOV" || arr.NatureOfEmployment == "SGOV" || arr.NatureOfEmployment == "PSU" || arr.NatureOfEmployment == "OTH") {
                count += 1;
              }
              var tempArr2 = [];
              if (this.jsonService.checkProperty(arr, "Salarys")) {
                if (this.jsonService.checkProperty(arr.Salarys, "NatureOfSalary")) {
                  if (this.jsonService.checkProperty(arr.Salarys.NatureOfSalary, "OthersIncDtls")) {
                    tempArr2 = arr.Salarys.NatureOfSalary.OthersIncDtls;
                  }
                }
              }
              if (tempArr2 != undefined) {
                for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
                  let tempElem2 = tempArr2[itQ2];
                  if (this.jsonService.checkProperty(arr, "Salarys")) {
                    if (this.jsonService.checkProperty(arr.Salarys, "NatureOfSalary")) {
                      if (this.jsonService.checkProperty(arr.Salarys.NatureOfSalary, "OthersIncDtls")) {
                        var arr2 = tempElem2;
                      }
                    }
                  }
                  if (arr2.NatureDesc == "1" || arr2.NatureDesc == "2") {
                    if (this.jsonService.checkProperty(arr2, "OthAmount")) {
                      basic_DA += arr2.OthAmount;
                    }
                  }
                }
              }
            }
          }
          if (count == 0) {
            base = 0;
          } else if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
            base = 0.14 * basic_DA;
          } else if (flagOne_CG_SG && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
            base = 0.14 * basic_DA;
          } else if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
            base = 0.1 * basic_DA;
          }
          sum = Math.min(base, this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCDEmployer'), Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          return Math.round(sum);
        } else {
          return Math.round(sum);
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80D": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I") {
            sum = Math.min(100000, this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.EligibleAmountOfDedn'));
          }
          if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") {
            sum = Math.min(50000, this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.EligibleAmountOfDedn'));
          }
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80DD": elem => {
        var flagAvail = false;
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI" && (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" || this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") || this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
            flagAvail = false;
          } else {
            flagAvail = true;
          }
          if (flagAvail) {
            return Math.min(this.jsonService.getData('Schedule80DD.DeductionAmount'), Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          }
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80DDB": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI" && (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" || this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") || this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          flagAvail = false;
        } else {
          flagAvail = true;
        }
        if (flagAvail) {
          if (this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80DDBUsrType') == "1") {
            if (this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80DDB') > 0) {
              sum = Math.min(40000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
            }
          }
          if (this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80DDBUsrType') == "2") {
            if (this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80DDB') > 0) {
              sum = Math.min(100000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
            }
          }
          sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80DDB'), sum);
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80E": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          flagAvail = true;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80E'), Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80EE": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          flagAvail = true;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80EE'), Math.min(50000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome'))));
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80EEA": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          flagAvail = true;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80EEA'), Math.min(150000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome'))));
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80EEB": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          flagAvail = true;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80EEB'), Math.min(150000, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome'))));
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80G": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = Math.min(this.jsonService.getData('Schedule80G.TotalEligibleDonationsUs80G'), Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80GG": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          flagAvail = true;
        }
        if (flagAvail) {
          var flag10_13A = false;
          var fixed = 0.0;
          var calculated = 0.0;
          var deductionsExcept80GG = 0.0;
          var tempArr1 = this.jsonService.getData('ScheduleS.AllwncExemptUs10.AllwncExemptUs10Dtls');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arr = tempElem1;
              if (arr.SalNatureDesc == "10(13A)") {
                flag10_13A = true;
                break;
              }
            }
          }
          if (flag10_13A) {
            fixed = 55000;
          } else {
            fixed = 60000;
          }
          deductionsExcept80GG = this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80C') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCC') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCDEmployeeOrSE') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCD1B') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCDEmployer') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80D') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80DD') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80DDB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80E') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EE') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EEA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EEB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80G') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80GGA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80GGC') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80QQB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80RRB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80TTA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80TTB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80U') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.AnyOthSec80CCH');
          calculated = Math.max(0, 0.25 * (this.jsonService.getData('PartB_TI.GrossTotalIncome') - deductionsExcept80GG));
          sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80GG'), fixed, calculated, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80GGA": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = this.jsonService.getData('Schedule80GGA.TotalEligibleDonationAmt80GGA');
          if (sum < 0) {
            sum = 0.0;
          }
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80GGC": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = this.jsonService.getData('Schedule80GGC.TotalEligibleDonationAmt80GGC');
          if (sum < 0) {
            sum = 0.0;
          }
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80QQB": elem => {
        var sum = 0.0;
        var flagAvail = false;
        var OS_amt = 0.0;
        var rrb_amt = 0.0;
        rrb_amt = this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80RRB');
        OS_amt = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.AnyOtherIncome');
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y" && (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "RES" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NOR") && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 12) {
          flagAvail = true;
        }
        if (rrb_amt >= OS_amt) {
          if (flagAvail) {
            return 0.0;
          }
        }
        if (rrb_amt < OS_amt) {
          if (flagAvail) {
            sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80QQB'), OS_amt - rrb_amt, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')), 300000);
            return sum;
          }
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80RRB": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y" && (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "RES" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NOR") && this.jsonService.getData('PartA_GEN1.FilingStatus.ReturnFileSec') != 12) {
          flagAvail = true;
        }
        if (flagAvail) {
          var OS_amt = 0.0;
          OS_amt = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.AnyOtherIncome');
          sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80RRB'), OS_amt, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')), 300000);
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80TTA": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "RES" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NOR") && this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB') <= "1966-04-01") {
            flagAvail = false;
          }
          if (flagAvail) {
            var OS_amt_1bi = 0.0;
            OS_amt_1bi = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IntrstFrmSavingBank');
            sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80TTA'), OS_amt_1bi, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')), 10000);
            return sum;
          } else {
            return sum;
          }
        }
        return sum;
      },
"ScheduleVIA.DeductUndChapVIA.Section80TTB": elem => {
        var sum = 0.0;
        var flagAvail = false;
        if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y" && (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "RES" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NOR") && this.jsonService.getData('PartA_GEN1.PersonalInfo.DOB') <= "1966-04-01" && this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80TTA') == 0) {
          flagAvail = true;
        }
        if (flagAvail) {
          var OS_amt_1bi_1bii = 0.0;
          OS_amt_1bi_1bii = this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IntrstFrmSavingBank') + this.jsonService.getData('ScheduleOS.IncOthThanOwnRaceHorse.IntrstFrmTermDeposit');
          sum = Math.min(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80TTB'), OS_amt_1bi_1bii, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')), 50000);
          return sum;
        } else {
          return sum;
        }
      },
"ScheduleVIA.DeductUndChapVIA.Section80U": elem => {
        var flagAvail = false;
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y" && (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "RES" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NOR")) {
            flagAvail = true;
          }
          if (flagAvail) {
            return Math.max(0, this.jsonService.getData('Schedule80U.DeductionAmount'));
          }
        }
      },
"ScheduleVIA.DeductUndChapVIA.TotalChapVIADeductions": elem => {
        var sum = 0.0;
        var allTheDeductions = 0.0;
        allTheDeductions = this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80C') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCC') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCDEmployeeOrSE') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCD1B') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80CCDEmployer') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80D') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80DD') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80DDB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80E') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EE') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EEA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80EEB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80G') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80GG') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80GGA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80GGC') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80QQB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80RRB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80TTA') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80TTB') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.Section80U') + this.jsonService.getData('ScheduleVIA.DeductUndChapVIA.AnyOthSec80CCH');
        sum = Math.min(allTheDeductions, Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome') - this.jsonService.getData('PartB_TI.IncChargeTaxSplRate111A112')));
        return sum;
      },
"ScheduleVIA.UsrDeductUndChapVIA.Form10BAAckNum": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return "";
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          return this.jsonService.globalVariables.get("ScheduleVIA_Gr89");
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Form10CCDAckNum": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return "";
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          return this.jsonService.globalVariables.get("ScheduleVIA_Gr109");
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Form10CCEAckNum": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return "";
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          return this.jsonService.globalVariables.get("ScheduleVIA_Gr115");
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.NameOfSpecDisease80DDB": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          return this.jsonService.globalVariables.get("ScheduleVIA_Gr51_2");
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.PRANDtls": elem => {
        if (this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCDEmployeeOrSE') <= 0 && this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCD1B') <= 0) {
          return [];
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.PRANDtls.PRANNum": elem => {
        if (this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCDEmployeeOrSE') <= 0 && this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCD1B') <= 0) {
          return "";
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80C": elem => {
        var sum = 0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = this.jsonService.getData('Schedule80C.TotalAmt');
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80CCC": elem => {
        var ccclen = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.getLength(this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.PensionContribution80CCC'), "array");
        var sum = 0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y" && ccclen > 0) {
          var tempArr1 = this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.PensionContribution80CCC');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arr = tempElem1;
              if (this.jsonService.checkProperty(arr, "Amount")) {
                sum += arr.Amount;
              }
            }
          }
          return sum;
        }
        return sum;
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80CCD1B": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80CCDEmployeeOrSE": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80D": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = this.jsonService.getData('Schedule80D.Sec80DSelfFamSrCtznHealth.EligibleAmountOfDedn');
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80DD": elem => {
        var flagAvail = false;
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          if (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NRI" && (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" || this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "H") || this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
            flagAvail = false;
          } else {
            flagAvail = true;
          }
          if (flagAvail) {
            return Math.min(this.jsonService.getData('Schedule80DD.DeductionAmount'), Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          }
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80DDB": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          return this.jsonService.globalVariables.get("ScheduleVIA_Gr51");
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80DDBUsrType": elem => {
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          return this.jsonService.globalVariables.get("ScheduleVIA_Gr51_1");
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80E": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = this.jsonService.getData('Schedule80E.TotalInterest80E');
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80EE": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = this.jsonService.getData('Schedule80EE.TotalInterest80EE');
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80EEA": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = this.jsonService.getData('Schedule80EEA.TotalInterest80EEA');
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80EEB": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = this.jsonService.getData('Schedule80EEB.TotalInterest80EEB');
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80G": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = Math.min(this.jsonService.getData('Schedule80G.TotalEligibleDonationsUs80G'), Math.max(0, this.jsonService.getData('PartB_TI.GrossTotalIncome')));
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80GG": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80GGA": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = this.jsonService.getData('Schedule80GGA.TotalDonationsUs80GGA');
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80GGC": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          sum = this.jsonService.getData('Schedule80GGC.TotalDonationsUs80GGC');
          if (sum < 0) {
            sum = 0.0;
          }
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80QQB": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80RRB": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80TTA": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          return this.jsonService.globalVariables.get("ScheduleVIA_Gr121");
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80TTB": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        }
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y") {
          return this.jsonService.globalVariables.get("ScheduleVIA_Gr127");
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.Section80U": elem => {
        var flagAvail = false;
        var sum = 0.0;
        if (this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "N") {
          return sum;
        } else {
          if (this.jsonService.getData('PartA_GEN1.PersonalInfo.Status') == "I" && this.jsonService.getData('PartA_GEN1.FilingStatus.OptOutNewTaxRegime') == "Y" && (this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "RES" || this.jsonService.getData('PartA_GEN1.FilingStatus.ResidentialStatus') == "NOR")) {
            flagAvail = true;
          }
          if (flagAvail) {
            return Math.max(0, this.jsonService.getData('Schedule80U.DeductionAmount'));
          }
        }
      },
"ScheduleVIA.UsrDeductUndChapVIA.TotalChapVIADeductions": elem => {
        var sum = 0.0;
        var allTheUsrDeductions = 0.0;
        allTheUsrDeductions = this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80C') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCC') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCDEmployeeOrSE') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCD1B') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80CCDEmployer') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80D') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80DD') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80DDB') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80E') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80EE') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80EEA') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80EEB') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80G') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80GG') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80GGA') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80GGC') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80QQB') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80RRB') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80TTA') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80TTB') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.Section80U') + this.jsonService.getData('ScheduleVIA.UsrDeductUndChapVIA.AnyOthSec80CCH');
        sum = allTheUsrDeductions;
        return sum;
      },
"Verification.Date": elem => {
        var date = this.jsonService.globalVariables.get("systemDate");
        return date;
      },
"Verification.Declaration.AssesseeVerName": elem => {
        if (this.jsonService.getData('Verification.Capacity') == "S") {
          var name = this.jsonService.getData('PartA_GEN1.PersonalInfo.AssesseeName.FirstName') + " " + this.jsonService.getData('PartA_GEN1.PersonalInfo.AssesseeName.MiddleName') + " " + this.jsonService.getData('PartA_GEN1.PersonalInfo.AssesseeName.SurNameOrOrgName');
          return name;
        }
      }
})
