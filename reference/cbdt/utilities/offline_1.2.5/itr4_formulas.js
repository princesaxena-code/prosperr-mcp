({
"Disclosure_Exempt_Income.Exempt_Income.ExemptUs10Total": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Disclosure_Exempt_Income.Exempt_Income.ExemptUs10Dtls');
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
"Disclosure_Exempt_Income.FinanclPartclrOfBusiness.TotCapLiabilities": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.PartnerMemberOwnCapital') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.SecuredLoans') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.UnSecuredLoans') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.Advances') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.SundryCreditors') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.OthrCurrLiab');
        return sum;
      },
"Disclosure_Exempt_Income.FinanclPartclrOfBusiness.TotalAssets": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.FixedAssets') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.Investments') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.Inventories') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.SundryDebtors') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.BalWithBanks') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.CashInHand') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.LoansAndAdvances') + this.jsonService.getData('Disclosure_Exempt_Income.FinanclPartclrOfBusiness.OtherAssets');
        return sum;
      },
"Disclosure_Exempt_Income.TurnoverGrsRcptForGSTINObj.TotalTurnoverGrsRcptGSTIN": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Disclosure_Exempt_Income.TurnoverGrsRcptForGSTINObj.TurnoverGrsRcptForGSTIN');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "AmtTurnGrossRcptGSTIN")) {
              sum += tempElem1.AmtTurnGrossRcptGSTIN;
            }
          }
        }
        return sum;
      },
"Gross_Total_Income.Grp0.GrossTotIncome": elem => {
        var sum = 0.0;
        if ((this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") && this.jsonService.getData('Gross_Total_Income.Income_From_HP.TotalIncomeChargeableUnHP') < 0) {
          sum = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.IncomeFromSal') + this.jsonService.getData('Gross_Total_Income.Income_From_OS.IncomeOthSrc') + this.jsonService.getData('Gross_Total_Income.Income_From_BP.IncChargeableUnderBus');
        } else {
          sum = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.IncomeFromSal') + this.jsonService.getData('Gross_Total_Income.Income_From_OS.IncomeOthSrc') + this.jsonService.getData('Gross_Total_Income.Income_From_BP.IncChargeableUnderBus') + this.jsonService.getData('Gross_Total_Income.Income_From_HP.TotalIncomeChargeableUnHP');
        }
        if (sum < 0) {
          return 0;
        } else {
          return sum;
        }
      },
"Gross_Total_Income.Grp0.GrossTotIncomeIncLTCG112A": elem => {
        var sum = 0.0;
        if ((this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") && this.jsonService.getData('Gross_Total_Income.Income_From_HP.TotalIncomeChargeableUnHP') < 0) {
          sum = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.IncomeFromSal') + this.jsonService.getData('Gross_Total_Income.Income_From_OS.IncomeOthSrc') + this.jsonService.getData('Gross_Total_Income.Income_From_BP.IncChargeableUnderBus') + this.jsonService.getData('LTCG112A.LongCap112A');
        } else {
          sum = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.IncomeFromSal') + this.jsonService.getData('Gross_Total_Income.Income_From_OS.IncomeOthSrc') + this.jsonService.getData('Gross_Total_Income.Income_From_BP.IncChargeableUnderBus') + this.jsonService.getData('Gross_Total_Income.Income_From_HP.TotalIncomeChargeableUnHP') + this.jsonService.getData('LTCG112A.LongCap112A');
        }
        return sum;
      },
"Gross_Total_Income.Income_From_BP.IncChargeableUnderBus": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADObject.PersumptiveInc44AD.Grp2.TotPersumptiveInc44AD') + this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADAObject.PersumptiveInc44ADA.TotPersumptiveInc44ADA') + this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44AEObject.PersumptiveInc44AE.TotPersumInc44AE');
        return sum;
      },
"Gross_Total_Income.Income_From_BP.P44ADAObject.PersumptiveInc44ADA.GrsReceipt": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADAObject.PersumptiveInc44ADA.GrsTrnOverBank44ADA') + this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADAObject.PersumptiveInc44ADA.GrsTotalTrnOverInCash44ADA') + this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADAObject.PersumptiveInc44ADA.GrsTrnOverAnyOthMode44ADA');
        return sum;
      },
"Gross_Total_Income.Income_From_BP.P44ADObject.PersumptiveInc44AD.Grp1.GrsTotalTrnOver": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADObject.PersumptiveInc44AD.Grp1.GrsTrnOverBank') + this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADObject.PersumptiveInc44AD.Grp1.GrsTrnOverAnyOthMode') + this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADObject.PersumptiveInc44AD.Grp1.GrsTotalTrnOverInCash');
        return sum;
      },
"Gross_Total_Income.Income_From_BP.P44ADObject.PersumptiveInc44AD.Grp2.TotPersumptiveInc44AD": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADObject.PersumptiveInc44AD.Grp2.PersumptiveInc44AD8Per');
        sum += this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADObject.PersumptiveInc44AD.Grp2.PersumptiveInc44AD6Per');
        return sum;
      },
"Gross_Total_Income.Income_From_BP.P44AEObject.GoodsDtlsUs44AE.PresumptiveIncome": elem => {
        var str = "";
        if (parseFloat(elem.value) > 0) {} else {
          return str;
        }
      },
"Gross_Total_Income.Income_From_BP.P44AEObject.PersumptiveInc44AE.SalInterestByFirm": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Personal_Information.Status') != "F") {
          return sum;
        }
      },
"Gross_Total_Income.Income_From_BP.P44AEObject.PersumptiveInc44AE.TotPersumInc44AE": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44AEObject.GoodsDtlsUs44AE');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "PresumptiveIncome")) {
              sum += tempElem1.PresumptiveIncome;
            }
          }
        }
        return sum;
      },
"Gross_Total_Income.Income_From_BP.P44AEObject.PersumptiveInc44AE.TotalPersumptiveInc": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44AEObject.PersumptiveInc44AE.TotPersumInc44AE') - this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44AEObject.PersumptiveInc44AE.SalInterestByFirm'));
        return sum;
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.AddressDetailWithZipCode.PinCode": elem => {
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
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.CountryCode') != "91") {
          return "";
        } else {}
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.AddressDetailWithZipCode.StateCode": elem => {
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
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.CountryCode') != "" && this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.CountryCode') != "91") {
          return "99";
        } else if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.PinCode'));
        }
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.AddressDetailWithZipCode.ZipCode": elem => {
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
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.AddressDetailWithZipCode.StateCode') == "99") {} else {
          return "";
        }
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.AsseseeShareProperty": elem => {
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
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.PropCoOwnedFlg') == "NO") {
          return sum;
        } else {
          var tempArr1 = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.CoOwners');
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
"Gross_Total_Income.Income_From_HP.PropertyDetails.CoOwners.CoOwnersSNo": elem => {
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
"Gross_Total_Income.Income_From_HP.PropertyDetails.Rentdetails.AnnualLetableValue": elem => {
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
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') == "S") {
          return 0.0;
        }
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.Rentdetails.AnnualOfPropOwned": elem => {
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
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') != "S") {
          var bal = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.BalanceALV');
          var share = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.AsseseeShareProperty');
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
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.Rentdetails.BalanceALV": elem => {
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
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') != "S") {
          gross = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualLetableValue');
          tax = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.TotalUnrealizedAndTax');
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
"Gross_Total_Income.Income_From_HP.PropertyDetails.Rentdetails.IncomeOfHP": elem => {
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
        annual = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualOfPropOwned');
        deduct = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.TotalDeduct');
        arrears = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.ArrearsUnrealizedRentRcvd');
        sum = annual - deduct + arrears;
        return sum;
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.Rentdetails.IntOnBorwCap": elem => {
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
        var amount = 0.0;
        var count = 1;
        var index = 0.0;
        var firstindex = 0.0;
        var selfflag = false;
        var tempArrS1 = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails');
        if (tempArrS1) {
          for (let itQS1 = 0; itQS1 < tempArrS1.length; itQS1++) {
            if (selfIndex == itQS1) {
              continue;
            }
            var tempElemS1 = tempArrS1[itQS1];
            var arr = tempElemS1;
            index = selfIndex;
            if (arr.IfLetOut == "S" && selfflag == false) {
              firstindex = itQS1;
              selfflag = true;
            }
            if (arr.IfLetOut == "S") {
              if (this.jsonService.checkProperty(arr, "Rentdetails")) {
                if (this.jsonService.checkProperty(arr.Rentdetails, "ScheduleUs24B")) {
                  if (this.jsonService.checkProperty(arr.Rentdetails.ScheduleUs24B, "TotalInterestUs24B")) {
                    var arr3 = arr.Rentdetails.ScheduleUs24B.TotalInterestUs24B;
                  }
                }
              }
              amount = amount + arr3;
              count += 1;
            }
          }
        }
        sum = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.ScheduleUs24B.TotalInterestUs24B');
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
          if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') == "S") {
            if (count == 2) {
              if (selfIndex == 0) {
                return Math.min(limit, sum);
              } else {
                return Math.min(Math.max(limit - amount, 0), sum);
              }
            } else {
              return Math.min(limit, sum);
            }
          } else {
            if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualLetableValue') > 0) {
              return sum;
            }
          }
        }
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') != "S" && this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualLetableValue') == 0) {
          return 0;
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') == "S") {
            return 0;
          } else {
            if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualLetableValue') > 0) {
              return sum;
            }
          }
        }
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') != "S" && this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualLetableValue') > 0) {
          return sum;
        }
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.Rentdetails.LocalTaxes": elem => {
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
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') == "S") {
          return 0.0;
        }
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.Rentdetails.RentNotRealized": elem => {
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
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') == "S") {
          return 0.0;
        }
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.Rentdetails.ScheduleUs24B.TotalInterestUs24B": elem => {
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
        var tempArr1 = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.ScheduleUs24B.ScheduleUs24BDtls');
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
"Gross_Total_Income.Income_From_HP.PropertyDetails.Rentdetails.ThirtyPercentOfBalance": elem => {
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
        var valuef = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.AnnualOfPropOwned');
        if (valuef > 0) {
          fieldf = valuef;
        }
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') != "S") {
          if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.BalanceALV') > 0) {
            fieldg = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(Math.max(0, 0.3 * fieldf), 0);
          }
        }
        return fieldg;
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.Rentdetails.TotalDeduct": elem => {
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
        var bal = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.ThirtyPercentOfBalance');
        if (bal > 0) {
          balance = bal;
        }
        var itr = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.IntOnBorwCap');
        if (itr > 0) {
          interest = itr;
        }
        var sum = balance + interest;
        return sum;
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.Rentdetails.TotalUnrealizedAndTax": elem => {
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
        if (this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.IfLetOut') != "S") {
          var rentrealised = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.RentNotRealized');
          if (rentrealised > 0) {
            rent = rentrealised;
          }
          var Localtax = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails.' + selfIndex.toString() + '.Rentdetails.LocalTaxes');
          if (Localtax > 0) {
            tax = Localtax;
          }
          sum = rent + tax;
        }
        return sum;
      },
"Gross_Total_Income.Income_From_HP.PropertyDetails.TenantDetails.TenantSNo": elem => {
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
"Gross_Total_Income.Income_From_HP.TotalIncomeChargeableUnHP": elem => {
        var sum = 0.0;
        var Limit = -200000;
        var tempArr1 = this.jsonService.getData('Gross_Total_Income.Income_From_HP.PropertyDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "Rentdetails")) {
              if (this.jsonService.checkProperty(arr.Rentdetails, "IncomeOfHP")) {
                sum += arr.Rentdetails.IncomeOfHP;
              }
            }
          }
        }
        return Math.max(Limit, sum);
      },
"Gross_Total_Income.Income_From_OS.DeductionUs57iia": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Gross_Total_Income.Income_From_OS.OthersIncDtlsOthSrc');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var el = tempElem1;
            if (el.Grp3.OthSrcNatureDesc == "FAP") {
              if (this.jsonService.checkProperty(el, "DeductionUs57iia_Dummy1")) {
                sum = sum + el.DeductionUs57iia_Dummy1;
              }
            }
          }
        }
        return sum;
      },
"Gross_Total_Income.Income_From_OS.IncomeOthSrc": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Gross_Total_Income.Income_From_OS.OthersIncDtlsOthSrc');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var el = tempElem1;
            if (this.jsonService.checkProperty(el, "Grp3")) {
              if (this.jsonService.checkProperty(el.Grp3, "OthSrcOthAmount")) {
                sum = sum + el.Grp3.OthSrcOthAmount;
              }
            }
          }
        }
        sum = Math.max(0, sum - this.jsonService.getData('Gross_Total_Income.Income_From_OS.DeductionUs57iia'));
        return sum;
      },
"Gross_Total_Income.Income_From_OS.OthersIncDtlsOthSrc.DividendInc.DateRange.Upto15Of6": elem => {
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
        var rootEl1 = this.jsonService.getData('Gross_Total_Income.Income_From_OS.OthersIncDtlsOthSrc.' + selfIndex.toString());
        if (rootEl1) {
          var sum = 0.0;
          if (this.jsonService.checkProperty(rootEl1, "DividendInc")) {
            if (this.jsonService.checkProperty(rootEl1.DividendInc, "DateRange")) {
              if (this.jsonService.checkProperty(rootEl1.DividendInc.DateRange, "Upto15Of9")) {
                sum = rootEl1.DividendInc.DateRange.Upto15Of9 + rootEl1.DividendInc.DateRange.Up16Of9To15Of12 + rootEl1.DividendInc.DateRange.Up16Of12To15Of3 + rootEl1.DividendInc.DateRange.Up16Of3To31Of3;
              }
            }
          }
          if (this.jsonService.checkProperty(rootEl1, "Grp3")) {
            if (this.jsonService.checkProperty(rootEl1.Grp3, "OthSrcOthAmount")) {
              var amt = rootEl1.Grp3.OthSrcOthAmount;
            }
          }
          if (amt > 0 && sum == 0) {
            return amt;
          }
        }
      },
"Gross_Total_Income.Income_From_OS.OthersIncDtlsOthSrc.FAPTotal_Dummy1": elem => {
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
        sum = this.jsonService.getData('Gross_Total_Income.Income_From_OS.OthersIncDtlsOthSrc.' + selfIndex.toString() + '.Grp3.OthSrcOthAmount') - this.jsonService.getData('Gross_Total_Income.Income_From_OS.OthersIncDtlsOthSrc.' + selfIndex.toString() + '.DeductionUs57iia_Dummy1');
        return sum;
      },
"Gross_Total_Income.Income_From_Salary.AllwncExemptUs10Dtls.SalOthAmount": elem => {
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
        hra = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ScheduleEA10_13A.EligbleExmpAllwncUs13A');
        if ((this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") && (this.jsonService.getData('Gross_Total_Income.Income_From_Salary.AllwncExemptUs10Dtls.' + selfIndex.toString() + '.SalNatureDesc') == "10(5)" || this.jsonService.getData('Gross_Total_Income.Income_From_Salary.AllwncExemptUs10Dtls.' + selfIndex.toString() + '.SalNatureDesc') == "10(13A)" || this.jsonService.getData('Gross_Total_Income.Income_From_Salary.AllwncExemptUs10Dtls.' + selfIndex.toString() + '.SalNatureDesc') == "10(14)(i)" || this.jsonService.getData('Gross_Total_Income.Income_From_Salary.AllwncExemptUs10Dtls.' + selfIndex.toString() + '.SalNatureDesc') == "10(14)(ii)")) {
          return 0;
        } else if ((this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") && this.jsonService.getData('Gross_Total_Income.Income_From_Salary.AllwncExemptUs10Dtls.' + selfIndex.toString() + '.SalNatureDesc') == "10(13A)") {
          return hra;
        } else if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
          return this.jsonService.globalVariables.get(this.jsonService.getData('Gross_Total_Income.Income_From_Salary.AllwncExemptUs10Dtls.' + selfIndex.toString() + '.SalNatureDesc'));
        }
      },
"Gross_Total_Income.Income_From_Salary.DeductionUs16": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
          return 0.0;
        } else {
          //formula here
          var sum = 0.0;
          sum += this.jsonService.getData('Gross_Total_Income.Income_From_Salary.DeductionUs16ia') + this.jsonService.getData('Gross_Total_Income.Income_From_Salary.EntertainmentAlw16ii') + this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ProfessionalTaxUs16iii');
          return sum;
        }
      },
"Gross_Total_Income.Income_From_Salary.DeductionUs16ia": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
          return 0.0;
        } else {
          var sum = 0.0;
          if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
            sum = Math.min(50000, this.jsonService.getData('Gross_Total_Income.Income_From_Salary.NetSalary'));
            return sum;
          } else if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
            sum = Math.min(75000, this.jsonService.getData('Gross_Total_Income.Income_From_Salary.NetSalary'));
            return sum;
          }
        }
      },
"Gross_Total_Income.Income_From_Salary.EntertainmentAlw16ii": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N" || this.jsonService.getData('Personal_Information.EmployerCategory') == "PE" || this.jsonService.getData('Personal_Information.EmployerCategory') == "PESG" || this.jsonService.getData('Personal_Information.EmployerCategory') == "PEPS" || this.jsonService.getData('Personal_Information.EmployerCategory') == "PEO" || this.jsonService.getData('Personal_Information.EmployerCategory') == "OTH" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.Status') == "H") {
          return 0.0;
        }
      },
"Gross_Total_Income.Income_From_Salary.GrossSalary": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
          return 0.0;
        } else {
          //formula here
          var sum = 0.0;
          sum += this.jsonService.getData('Gross_Total_Income.Income_From_Salary.NatureOfSalary') + this.jsonService.getData('Gross_Total_Income.Income_From_Salary.PerquisitesValue') + this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ProfitsInSalary');
          return sum;
        }
      },
"Gross_Total_Income.Income_From_Salary.IncomeFromSal": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
          return 0.0;
        } else {
          //formula here
          var sum = 0.0;
          sum = Math.max(0, this.jsonService.getData('Gross_Total_Income.Income_From_Salary.NetSalary') - this.jsonService.getData('Gross_Total_Income.Income_From_Salary.DeductionUs16'));
          return sum;
        }
      },
"Gross_Total_Income.Income_From_Salary.NatureOfSalary": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
          return 0.0;
        }
      },
"Gross_Total_Income.Income_From_Salary.NetSalary": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
          return 0.0;
        } else {
          //formula here
          var sum = 0.0;
          sum = Math.max(0, this.jsonService.getData('Gross_Total_Income.Income_From_Salary.GrossSalary') - this.jsonService.getData('Gross_Total_Income.Income_From_Salary.TotalAllwncExemptUs10'));
          return sum;
        }
      },
"Gross_Total_Income.Income_From_Salary.PerquisitesValue": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
          return 0.0;
        }
      },
"Gross_Total_Income.Income_From_Salary.ProfessionalTaxUs16iii": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N" || this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
          return 0.0;
        }
      },
"Gross_Total_Income.Income_From_Salary.ProfitsInSalary": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
          return 0.0;
        }
      },
"Gross_Total_Income.Income_From_Salary.ScheduleEA10_13A.ActlRentPaid10Per": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ScheduleEA10_13A.ActlRentPaid') - 0.1 * this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ScheduleEA10_13A.DtlsSalUsSec171');
        if (sum < 0) {
          return 0;
        } else {
          return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
        }
      },
"Gross_Total_Income.Income_From_Salary.ScheduleEA10_13A.DtlsSalUsSec171": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ScheduleEA10_13A.BasicSalary') + this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ScheduleEA10_13A.DearnessAllwnc');
        return sum;
      },
"Gross_Total_Income.Income_From_Salary.ScheduleEA10_13A.EligbleExmpAllwncUs13A": elem => {
        var sum = 0.0;
        var sum1 = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ScheduleEA10_13A.ActlHRARecv');
        var sum2 = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ScheduleEA10_13A.ActlRentPaid10Per');
        var sum3 = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ScheduleEA10_13A.Sal40Or50Per');
        sum = Math.min(sum1, sum2, sum3);
        if (sum < 0) {
          return 0;
        } else {
          return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
        }
      },
"Gross_Total_Income.Income_From_Salary.TotalAllwncExemptUs10": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
          return 0.0;
        } else {
          //formula here
          var sum = 0.0;
          var tempArr1 = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.AllwncExemptUs10Dtls');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              if (this.jsonService.checkProperty(tempElem1, "SalOthAmount")) {
                sum += tempElem1.SalOthAmount;
              }
            }
          }
          return sum;
        }
      },
"LTCG112A.LongCap112A": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('LTCG112A.TotSaleCnsdrn') - this.jsonService.getData('LTCG112A.TotCstAcqisn'));
        return sum;
      },
"Personal_Information.Bank_Details.BankAccountDtls.AddtnlBankDetails.BankName": elem => {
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
        return this.jsonService.getSpecialEnumValue("ifsc", this.jsonService.getData('Personal_Information.Bank_Details.BankAccountDtls.AddtnlBankDetails.' + selfIndex.toString() + '.IFSCCode'));
      },
"Personal_Information.Contact.Address.AddressDetails.CountryCode": elem => {
        if (this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.StateCode') != "99") {
          return "91";
        } else {
          if (elem.value == "91") {
            return "Select";
          }
        }
      },
"Personal_Information.Contact.Address.AddressDetails.PinCode": elem => {
        if (this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.ZipCode') != "") {
          return "";
        }
      },
"Personal_Information.Contact.Address.AddressDetails.StateCode": elem => {
        if (this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.PinCode'));
        } else if (this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.ZipCode') != "") {
          return "99";
        }
      },
"Personal_Information.Contact.Address.AlternateAddress.CityOrTownOrDistrict": elem => {
        var val = this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.CityOrTownOrDistrict');
        if (this.jsonService.getData('Personal_Information.Contact.Address.SecondaryAdd') == "Y") {
          return val;
        }
      },
"Personal_Information.Contact.Address.AlternateAddress.CountryCode": elem => {
        if (this.jsonService.getData('Personal_Information.Contact.Address.SecondaryAdd') == "N") {
          if (this.jsonService.getData('Personal_Information.Contact.Address.AlternateAddress.StateCode') != "99") {
            return "91";
          } else {
            if (elem.value == "91") {
              return "Select";
            }
          }
        }
        var val = this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.CountryCode');
        if (this.jsonService.getData('Personal_Information.Contact.Address.SecondaryAdd') == "Y") {
          this.jsonService.setData("Personal_Information.Contact.Address.AlternateAddress.CountryCode", val);
        }
      },
"Personal_Information.Contact.Address.AlternateAddress.LocalityOrArea": elem => {
        var val = this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.LocalityOrArea');
        if (this.jsonService.getData('Personal_Information.Contact.Address.SecondaryAdd') == "Y") {
          return val;
        }
      },
"Personal_Information.Contact.Address.AlternateAddress.PinCode": elem => {
        if (this.jsonService.getData('Personal_Information.Contact.Address.AlternateAddress.ZipCode') != "") {
          return "";
        }
        var val = this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.PinCode');
        if (this.jsonService.getData('Personal_Information.Contact.Address.SecondaryAdd') == "Y") {
          return val;
        }
        if (parseFloat(elem.value) == 0) {
          return "";
        }
      },
"Personal_Information.Contact.Address.AlternateAddress.ResidenceName": elem => {
        var val = this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.ResidenceName');
        if (this.jsonService.getData('Personal_Information.Contact.Address.SecondaryAdd') == "Y") {
          return val;
        }
      },
"Personal_Information.Contact.Address.AlternateAddress.ResidenceNo": elem => {
        var val = this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.ResidenceNo');
        if (this.jsonService.getData('Personal_Information.Contact.Address.SecondaryAdd') == "Y") {
          return val;
        }
      },
"Personal_Information.Contact.Address.AlternateAddress.RoadOrStreet": elem => {
        var val = this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.RoadOrStreet');
        if (this.jsonService.getData('Personal_Information.Contact.Address.SecondaryAdd') == "Y") {
          return val;
        }
      },
"Personal_Information.Contact.Address.AlternateAddress.StateCode": elem => {
        if (this.jsonService.getData('Personal_Information.Contact.Address.AlternateAddress.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('Personal_Information.Contact.Address.AlternateAddress.PinCode'));
        } else if (this.jsonService.getData('Personal_Information.Contact.Address.AlternateAddress.ZipCode') != "") {
          return "99";
        }
      },
"Personal_Information.Contact.Address.AlternateAddress.ZipCode": elem => {
        var val = this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.ZipCode');
        if (this.jsonService.getData('Personal_Information.Contact.Address.SecondaryAdd') == "Y") {
          return val;
        }
      },
"Personal_Information.Contact.ContactDetails.Mobile_No1.CountryCodeMobile": elem => {
        if (this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.CountryCode') == "91") {
          return 91;
        }
      },
"Personal_Information.Contact.ContactDetails.Mobile_No1.MobileNo": elem => {
        if (parseFloat(elem.value) == 0) {
          return "";
        }
      },
"Personal_Information.Contact.ContactDetails.Mobile_No2.CountryCodeMobileNoSec": elem => {
        if (this.jsonService.getData('Personal_Information.Contact.ContactDetails.Mobile_No2.MobileNoSec') > 0) {
          if (this.jsonService.getData('Personal_Information.Contact.Address.AddressDetails.CountryCode') == "91") {
            return 91;
          }
        }
      },
"Personal_Information.EmployerCategory": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F") {
          return "NA";
        }
      },
"Personal_Information.FilingStatus.ItrFilingDueDate": elem => {
        var str = "";
        str = "2026-08-31";
        return str;
      },
"Personal_Information.FilingStatus.ReturnDetails.NoticeDateUnderSec": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 13 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 14 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 18 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 16 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 20) {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.ReturnDetails.NoticeNo": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 13 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 14 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 18 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 16 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 20) {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.ReturnDetails.OrigRetFiledDate": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 17 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 18 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 21) {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.ReturnDetails.ReceiptNo": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 17 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 18 || this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 21) {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.AssYrF10IEANewTaxReg": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y") {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAAckNoCurrAYNewTax": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y") {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAAckNoCurrAYOldTax": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.Form10IEAEarlierAYOldRegime') != "Y") {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.Form10IEAEarlierAYOldRegime') != "N") {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.F10IEADateCurrAYNewTax": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y") {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.F10IEADateCurrAYOldTax": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.Form10IEAEarlierAYOldRegime') != "Y") {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.Form10IEAAssYear": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.Form10IEAEarlierAYOldRegime') == "Y") {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.Form10IEAEarlierAYAckNewRegime": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y") {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.Form10IEAEarlierAYAckOldRegime": elem => {
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.Form10IEAEarlierAYOldRegime') == "Y") {} else {
          return "";
        }
      },
"Personal_Information.FilingStatus.TaxRegimeDetails.Form10IEAEarlierAYOldRegime": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "F") {
          return "NA";
        }
      },
"Personal_Information.Profile.SurNameOrOrgName": elem => {
        var name = elem.value;
        var name1 = this.jsonService.getData('Personal_Information.Profile.FirstName') + this.jsonService.getData('Personal_Information.Profile.MiddleName');
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F") {
          return name1 + name;
        } else if (this.jsonService.getData('Personal_Information.Status') == "I") {
          if (name.includes(name1)) {
            if (this.jsonService.checkProperty(name, "replace")) {
              if (this.jsonService.checkProperty(name, "replace")) {
                name = name.replace(name1, '');
              }
            }
            return name;
          }
        }
      },
"Personal_Information.RefundDue": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('TaxSummaryDetails.Amount_Payable.TotalTaxesPaid_Dummy2') - this.jsonService.getData('TaxSummaryDetails.Amount_Payable.TotTaxPlusIntrstPay_Dummy2'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, -1);
      },
"TaxReturnPreparer.ReImbFrmGov": elem => {
        var sum = 0.0;
        if (parseFloat(elem.value) > 0) {} else {
          return sum;
        }
      },
"TaxSummaryDetails.Amount_Payable.BalTaxPayable": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('TaxSummaryDetails.Amount_Payable.TotTaxPlusIntrstPay_Dummy2') - this.jsonService.getData('TaxSummaryDetails.Amount_Payable.TotalTaxesPaid_Dummy2'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, -1);
      },
"TaxSummaryDetails.Amount_Payable.Refund": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('TaxSummaryDetails.Amount_Payable.TotalTaxesPaid_Dummy2') - this.jsonService.getData('TaxSummaryDetails.Amount_Payable.TotTaxPlusIntrstPay_Dummy2'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, -1);
      },
"TaxSummaryDetails.Amount_Payable.TotTaxPlusIntrstPay_Dummy2": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Total_Tax_Fee_Intrst.TotTaxPlusIntrstPay');
        return sum;
      },
"TaxSummaryDetails.Amount_Payable.TotalTaxesPaid_Dummy2": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Tax_Paid.TotalTaxesPaid');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.GTI_Summary.GrossTotIncome_Dummy2": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.GTI_Summary.IncomeFromSal_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.IncomeFromSal');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.GTI_Summary.IncomeOthSrc": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Gross_Total_Income.Income_From_OS.IncomeOthSrc');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.GTI_Summary.TotalIncomeOfBP_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Gross_Total_Income.Income_From_BP.IncChargeableUnderBus');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.GTI_Summary.TotalIncomeOfHP_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Gross_Total_Income.Income_From_HP.TotalIncomeChargeableUnHP');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80CCC_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCC.SysSection80CCC');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80CCD1B_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1B.SysSection80CCD1B');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80CCDEmployeeOrSE_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1.SysSection80CCDEmployeeOrSE');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80CCDEmployer_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD2.SysSection80CCDEmployer');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80CCH_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCH.SysSection80CCH');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80C_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.SysSection80C');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80DDB_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.SysSection80DDB');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80DD_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.SysSection80DD');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80D_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.SysSection80D');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80EEA_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEA.SysSection80EEA');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80EEB_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEB.SysSection80EEB');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80EE_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EE.SysSection80EE');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80E_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80E.SysSection80E');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80GGC_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.SysSection80GGC');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80GG_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GG.SysSection80GG');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80G_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.SysSection80G');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80TTA_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTA.SysSection80TTA');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80TTB_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTB.SysSection80TTB');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TD_Summary.SysSection80U_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.SysSection80U');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Income.TotalIncome_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.EducationCess_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.EducationCess');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.FeeFurnish234I_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.FeeFurnish234I');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.GrossTaxLiability_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.GrossTaxLiability');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.IntrstPayUs234A_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.IntrstPayUs234A');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.IntrstPayUs234B_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.IntrstPayUs234B');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.IntrstPayUs234C_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.IntrstPayUs234C');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.LateFilingFee234F_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.LateFilingFee234F');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.NetTaxLiability_Dummy2": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.NetTaxLiability');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.Rebate87A_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.Section89_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Section89');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.TaxPayableOnRebate_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.TaxPayableOnRebate');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.TotTaxPlusIntrstPay_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Total_Tax_Fee_Intrst.TotTaxPlusIntrstPay');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.TotalIntrstPay_Dummy2": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.TotalIntrstPay');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTFI_Summary.TotalTaxPayable_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Tax_Pay_Tot_Inc.TotalTaxPayable');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.AdvanceTax": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Tax_Paid.ScheduleIT.TaxPayment');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arrIT = tempElem1;
            if (arrIT.DateDep >= "2025-04-01" && arrIT.DateDep <= "2026-03-31") {
              if (this.jsonService.checkProperty(arrIT, "Amt")) {
                sum += arrIT.Amt;
              }
            }
          }
        }
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.SelfAssessmentTax": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Tax_Paid.ScheduleIT.TaxPayment');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arrIT = tempElem1;
            if (arrIT.DateDep >= "2026-04-01") {
              if (this.jsonService.checkProperty(arrIT, "Amt")) {
                sum += arrIT.Amt;
              }
            }
          }
        }
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Tax_Paid.ScheduleTCS.TotalSchTCS');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS1_Extra1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Tax_Paid.TDSonSalaries.TotalTDSonSalaries');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS2_Extra1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Tax_Paid.TDSonOthThanSals.TotalTDSonOthThanSals');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS3_Extra1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Tax_Paid.ScheduleTDS3Dtls.TotalTDS3Details');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS_Unused1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS1_Extra1') + this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS2_Extra1') + this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS3_Extra1');
        return sum;
      },
"TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TotalTaxesPaid_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Tax_Paid.TotalTaxesPaid');
        return sum;
      },
"Tax_Paid.ScheduleIT.TotalTaxPayments": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Tax_Paid.ScheduleIT.TaxPayment');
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
"Tax_Paid.ScheduleTCS.TotalSchTCS": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Tax_Paid.ScheduleTCS.TCS');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "AmtTCSClaimedThisYear")) {
              sum += tempElem1.AmtTCSClaimedThisYear;
            }
          }
        }
        return sum;
      },
"Tax_Paid.ScheduleTDS3Dtls.TDS3Details.TDSCreditCarriedFwd": elem => {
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
        sum += this.jsonService.getData('Tax_Paid.ScheduleTDS3Dtls.TDS3Details.' + selfIndex.toString() + '.Grp9.BroughtFwdTDSAmt');
        sum += this.jsonService.getData('Tax_Paid.ScheduleTDS3Dtls.TDS3Details.' + selfIndex.toString() + '.Grp10.TDSDeducted');
        sum -= this.jsonService.getData('Tax_Paid.ScheduleTDS3Dtls.TDS3Details.' + selfIndex.toString() + '.Grp11.TDSClaimed');
        return Math.max(0, sum);
      },
"Tax_Paid.ScheduleTDS3Dtls.TotalTDS3Details": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Tax_Paid.ScheduleTDS3Dtls.TDS3Details');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Grp11")) {
              if (this.jsonService.checkProperty(tempElem1.Grp11, "TDSClaimed")) {
                sum += tempElem1.Grp11.TDSClaimed;
              }
            }
          }
        }
        return sum;
      },
"Tax_Paid.TDSonOthThanSals.TDSonOthThanSalDtls.TDSCreditCarriedFwd": elem => {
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
        sum += this.jsonService.getData('Tax_Paid.TDSonOthThanSals.TDSonOthThanSalDtls.' + selfIndex.toString() + '.Grp5.BroughtFwdTDSAmt');
        sum += this.jsonService.getData('Tax_Paid.TDSonOthThanSals.TDSonOthThanSalDtls.' + selfIndex.toString() + '.Grp6.TDSDeducted');
        sum -= this.jsonService.getData('Tax_Paid.TDSonOthThanSals.TDSonOthThanSalDtls.' + selfIndex.toString() + '.Grp7.TDSClaimed');
        return Math.max(0, sum);
      },
"Tax_Paid.TDSonOthThanSals.TotalTDSonOthThanSals": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Tax_Paid.TDSonOthThanSals.TDSonOthThanSalDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Grp7")) {
              if (this.jsonService.checkProperty(tempElem1.Grp7, "TDSClaimed")) {
                sum += tempElem1.Grp7.TDSClaimed;
              }
            }
          }
        }
        return sum;
      },
"Tax_Paid.TDSonSalaries.TDSonSalary.EmployerOrDeductorOrCollectDetl.EmployerOrDeductorOrCollecterName": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F") {
          return "";
        }
      },
"Tax_Paid.TDSonSalaries.TDSonSalary.EmployerOrDeductorOrCollectDetl.TAN": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F") {
          return "";
        }
      },
"Tax_Paid.TDSonSalaries.TDSonSalary.IncChrgSal": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F") {
          return 0;
        }
      },
"Tax_Paid.TDSonSalaries.TDSonSalary.TotalTDSSal": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F") {
          return 0;
        }
      },
"Tax_Paid.TDSonSalaries.TotalTDSonSalaries": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Tax_Paid.TDSonSalaries.TDSonSalary');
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
"Tax_Paid.TotalTaxesPaid": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Tax_Paid.ScheduleIT.TotalTaxPayments') + this.jsonService.getData('Tax_Paid.ScheduleTCS.TotalSchTCS') + this.jsonService.getData('Tax_Paid.ScheduleTDS3Dtls.TotalTDS3Details') + this.jsonService.getData('Tax_Paid.TDSonOthThanSals.TotalTDSonOthThanSals') + this.jsonService.getData('Tax_Paid.TDSonSalaries.TotalTDSonSalaries');
        return sum;
      },
"Total_Deductions.ScheduleVIA.AnyOthDeduct_Dummy1.SysSection_Dummy1": elem => {
        return 0;
      },
"Total_Deductions.ScheduleVIA.AnyOthDeduct_Dummy1.UsrSection_Dummy1": elem => {
        return 0;
      },
"Total_Deductions.ScheduleVIA.Sec80C.Schedule80C.TotalAmt": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.Schedule80C.Schedule80CDtls');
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
"Total_Deductions.ScheduleVIA.Sec80C.SysSection80C": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.UsrSection80C'), Math.min(150000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'))));
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80C.UsrSection80C": elem => {
        var clen = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.getLength(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.Schedule80C.Schedule80CDtls'), "array");
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.Schedule80C.TotalAmt');
        if (this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else if ((this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") && clen > 0) {
          return sum;
        } else if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
          return this.jsonService.globalVariables.get("Sec80C");
        }
      },
"Total_Deductions.ScheduleVIA.Sec80CCC.SysSection80CCC": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCC.UsrSection80CCC'), Math.min(150000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'))) - this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.SysSection80C'));
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80CCC.UsrSection80CCC": elem => {
        var ccclen = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.getLength(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCC.Schedule80CCC.PensionContribution80CCC'), "array");
        var sum = 0.0;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return sum;
        } else if ((this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") && ccclen > 0) {
          var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCC.Schedule80CCC.PensionContribution80CCC');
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
        } else if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
          return this.jsonService.globalVariables.get("Sec80CCC");
        }
      },
"Total_Deductions.ScheduleVIA.Sec80CCD1.SysSection80CCDEmployeeOrSE": elem => {
        var sum = 0.0;
        var flagAvail = true;
        var SalProLessAllow = 0.0;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          var base = 0.0;
          if (this.jsonService.getData('Personal_Information.EmployerCategory') == "PSU" || this.jsonService.getData('Personal_Information.EmployerCategory') == "SGOV" || this.jsonService.getData('Personal_Information.EmployerCategory') == "CGOV" || this.jsonService.getData('Personal_Information.EmployerCategory') == "OTH") {
            SalProLessAllow = Math.max(0, this.jsonService.getData('Gross_Total_Income.Income_From_Salary.NatureOfSalary') + this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ProfitsInSalary') - this.jsonService.getData('Gross_Total_Income.Income_From_Salary.TotalAllwncExemptUs10'));
            base = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1.UsrSection80CCDEmployeeOrSE'), 0.1 * SalProLessAllow);
          } else if (this.jsonService.getData('Personal_Information.EmployerCategory') == "PE" || this.jsonService.getData('Personal_Information.EmployerCategory') == "PESG" || this.jsonService.getData('Personal_Information.EmployerCategory') == "PEPS" || this.jsonService.getData('Personal_Information.EmployerCategory') == "PEO" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
            base = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1.UsrSection80CCDEmployeeOrSE'), Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')) * 0.2);
          }
          sum = Math.min(base, Math.min(150000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'))) - this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.SysSection80C') - this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCC.SysSection80CCC'));
          return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
        } else {
          return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
        }
      },
"Total_Deductions.ScheduleVIA.Sec80CCD1.UsrSection80CCDEmployeeOrSE": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return sum;
        } else {
          return this.jsonService.globalVariables.get("Sec80CCD1");
        }
      },
"Total_Deductions.ScheduleVIA.Sec80CCD1B.SysSection80CCD1B": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1B.UsrSection80CCD1B'), 50000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80CCD1B.UsrSection80CCD1B": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return sum;
        } else {
          return this.jsonService.globalVariables.get("Sec80CCD1B");
        }
      },
"Total_Deductions.ScheduleVIA.Sec80CCD2.SysSection80CCDEmployer": elem => {
        var sum = 0.0;
        var flagAvail = true;
        var SalProLessAllow = 0.0;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F") {
          flagAvail = false;
        }
        if (flagAvail) {
          var base = 0.0;
          if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
            if (this.jsonService.getData('Personal_Information.EmployerCategory') == "PSU" || this.jsonService.getData('Personal_Information.EmployerCategory') == "OTH") {
              SalProLessAllow = Math.max(0, this.jsonService.getData('Gross_Total_Income.Income_From_Salary.NatureOfSalary') + this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ProfitsInSalary') - this.jsonService.getData('Gross_Total_Income.Income_From_Salary.TotalAllwncExemptUs10'));
              base = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD2.UsrSection80CCDEmployer'), 0.1 * SalProLessAllow);
            } else if (this.jsonService.getData('Personal_Information.EmployerCategory') == "CGOV" || this.jsonService.getData('Personal_Information.EmployerCategory') == "SGOV") {
              SalProLessAllow = Math.max(0, this.jsonService.getData('Gross_Total_Income.Income_From_Salary.NatureOfSalary') + this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ProfitsInSalary') - this.jsonService.getData('Gross_Total_Income.Income_From_Salary.TotalAllwncExemptUs10'));
              base = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD2.UsrSection80CCDEmployer'), 0.14 * SalProLessAllow);
            } else {
              base = 0.0;
            }
          } else if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
            if (this.jsonService.getData('Personal_Information.EmployerCategory') == "PSU" || this.jsonService.getData('Personal_Information.EmployerCategory') == "OTH" || this.jsonService.getData('Personal_Information.EmployerCategory') == "CGOV" || this.jsonService.getData('Personal_Information.EmployerCategory') == "SGOV") {
              SalProLessAllow = Math.max(0, this.jsonService.getData('Gross_Total_Income.Income_From_Salary.NatureOfSalary') + this.jsonService.getData('Gross_Total_Income.Income_From_Salary.ProfitsInSalary') - this.jsonService.getData('Gross_Total_Income.Income_From_Salary.TotalAllwncExemptUs10'));
              base = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD2.UsrSection80CCDEmployer'), 0.14 * SalProLessAllow);
            }
          }
          sum = Math.min(base, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
          return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
        } else {
          return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
        }
      },
"Total_Deductions.ScheduleVIA.Sec80CCD2.UsrSection80CCDEmployer": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.EmployerCategory') == "PESG" || this.jsonService.getData('Personal_Information.EmployerCategory') == "PE" || this.jsonService.getData('Personal_Information.EmployerCategory') == "PEPS" || this.jsonService.getData('Personal_Information.EmployerCategory') == "PEO" || this.jsonService.getData('Personal_Information.EmployerCategory') == "NA") {
          return 0;
        } else {
          return this.jsonService.globalVariables.get("Sec80CCD2");
        }
      },
"Total_Deductions.ScheduleVIA.Sec80CCH.SysSection80CCH": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncomeIncLTCG112A') < 0) {
          return 0;
        } else {
          if (this.jsonService.getData('Personal_Information.EmployerCategory') != "CGOV" || this.jsonService.getData('Personal_Information.Profile.DOB') < "1999-03-31" || this.jsonService.getData('Personal_Information.Profile.DOB') > "2009-04-01") {
            flagAvail = false;
          }
          if (flagAvail) {
            sum = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCH.UsrSection80CCH'), 0.462 * this.jsonService.getData('Gross_Total_Income.Income_From_Salary.NatureOfSalary'));
            if (sum > 288000) {
              return 288000;
            } else {
              return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
            }
          } else {
            return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
          }
        }
      },
"Total_Deductions.ScheduleVIA.Sec80CCH.UsrSection80CCH": elem => {
        if (this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncomeIncLTCG112A') < 0) {
          return 0;
        }
        if (this.jsonService.getData('Personal_Information.EmployerCategory') != "CGOV" && this.jsonService.getData('Personal_Information.EmployerCategory') != "SCJ" || this.jsonService.getData('Personal_Information.Profile.DOB') < "1999-03-31" || this.jsonService.getData('Personal_Information.Profile.DOB') > "2009-04-01") {
          return 0;
        }
        return this.jsonService.globalVariables.get("Sec80CCH");
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.EligibleAmountOfDedn": elem => {
        var sum = 0.0;
        sum = Math.min(100000, this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SelfAndFamily') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SelfAndFamilySeniorCitizen') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Parents') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizen'));
        return Math.min(this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'), sum);
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.HealthInsPremSlfFam": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "Y" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamHIDtls.Sch80DInsDtls');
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
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremParents": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "Y" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsHIDtls.Sch80DInsDtls');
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
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremParentsSrCtzn": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "N" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsSrCtznHIDtls.Sch80DInsDtls');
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
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremSlfFamSrCtzn": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "N" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamSrCtznHIDtls.Sch80DInsDtls');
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
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.MedicalExpParentsSrCtzn": elem => {
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "N" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
          return 0.0;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.MedicalExpSlfFamSrCtzn": elem => {
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "N" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return 0.0;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Parents": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "Y" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
          return sum;
        }
        sum = Math.min(25000, this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremParents') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpParents'));
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizen": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "N" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
          return sum;
        }
        sum = Math.min(50000, this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremParentsSrCtzn') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpParentsSrCtzn') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.MedicalExpParentsSrCtzn'));
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F") {
          return "P";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpParents": elem => {
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "Y" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
          return 0.0;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpParentsSrCtzn": elem => {
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "N" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
          return 0.0;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpSlfFam": elem => {
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "Y" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return 0.0;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpSlfFamSrCtzn": elem => {
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "N" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return 0.0;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsHIDtls.TotalPayments": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "Y" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsHIDtls.Sch80DInsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "HealthInsAmt")) {
              sum += arr.HealthInsAmt;
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsSrCtznHIDtls.TotalPayments": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "N" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.ParentsSeniorCitizenFlag') == "P") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DParentsSrCtznHIDtls.Sch80DInsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "HealthInsAmt")) {
              sum += arr.HealthInsAmt;
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamHIDtls.TotalPayments": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "Y" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamHIDtls.Sch80DInsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "HealthInsAmt")) {
              sum += arr.HealthInsAmt;
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamSrCtznHIDtls.TotalPayments": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "N" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return sum;
        }
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.Sec80DSelfFamSrCtznHIDtls.Sch80DInsDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr = tempElem1;
            if (this.jsonService.checkProperty(arr, "HealthInsAmt")) {
              sum += arr.HealthInsAmt;
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SelfAndFamily": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "Y" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return sum;
        }
        sum = Math.min(25000, this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpSlfFam') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.HealthInsPremSlfFam'));
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SelfAndFamilySeniorCitizen": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "N" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag') == "S") {
          return sum;
        }
        sum = Math.min(50000, this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.HlthInsPremSlfFamSrCtzn') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.PrevHlthChckUpSlfFamSrCtzn') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.MedicalExpSlfFamSrCtzn'));
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.SeniorCitizenFlag": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "F") {
          return "S";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80D.SysSection80D": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.EligibleAmountOfDedn');
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80D.UsrSection80D": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.Schedule80D.Sec80DSelfFamSrCtznHealth.EligibleAmountOfDedn');
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80DD.Schedule80DD.DeductionAmount": elem => {
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.Schedule80DD.NatureOfDisability') == "1") {
          return Math.min(75000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
        } else if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.Schedule80DD.NatureOfDisability') == "2") {
          return Math.min(125000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
        } else {
          return 0;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80DD.Schedule80DD.Form10IAAckNum": elem => {
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.Schedule80DD.TypeOfDisability') == "2") {
          return "";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80DD.SysSection80DD": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.Schedule80DD.NatureOfDisability') == "1") {
            if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.UsrSection80DD') > 0) {
              sum = Math.min(75000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
            }
          }
          if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.Schedule80DD.NatureOfDisability') == "2") {
            if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.UsrSection80DD') > 0) {
              sum = Math.min(125000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
            }
          }
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80DD.UsrSection80DD": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.Schedule80DD.NatureOfDisability') == "1") {
            return Math.min(75000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
          } else if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.Schedule80DD.NatureOfDisability') == "2") {
            return Math.min(125000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
          }
        }
      },
"Total_Deductions.ScheduleVIA.Sec80DDB.SysSection80DDB": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.Section80DDBUsrType') == "1") {
            if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.UsrSection80DDB') > 0) {
              sum = Math.min(40000, Math.max(0, Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.UsrSection80DDB'), this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'))));
            }
          }
          if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.Section80DDBUsrType') == "2") {
            if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.UsrSection80DDB') > 0) {
              sum = Math.min(100000, Math.max(0, Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.UsrSection80DDB'), this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'))));
            }
          }
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80DDB.UsrSection80DDB": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return this.jsonService.globalVariables.get("Sec80DDB");
        }
      },
"Total_Deductions.ScheduleVIA.Sec80E.Schedule80E.TotalInterest80E": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80E.Schedule80E.Schedule80EDtls');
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
"Total_Deductions.ScheduleVIA.Sec80E.SysSection80E": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80E.UsrSection80E'), Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80E.UsrSection80E": elem => {
        var elen = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.getLength(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80E.Schedule80E.Schedule80EDtls'), "array");
        var sum = 0.0;
        sum += this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80E.Schedule80E.TotalInterest80E');
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else if ((this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") && elen > 0) {
          return sum;
        } else if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
          return this.jsonService.globalVariables.get("Sec80E");
        }
      },
"Total_Deductions.ScheduleVIA.Sec80EE.Schedule80EE.TotalInterest80EE": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EE.Schedule80EE.Schedule80EEDtls');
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
"Total_Deductions.ScheduleVIA.Sec80EE.SysSection80EE": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EE.UsrSection80EE'), Math.min(50000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'))));
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80EE.UsrSection80EE": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EE.Schedule80EE.TotalInterest80EE');
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80EEA.Schedule80EEA.TotalInterest80EEA": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEA.Schedule80EEA.Schedule80EEADtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Interest80EEA")) {
              sum += tempElem1.Interest80EEA;
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80EEA.SysSection80EEA": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EE.SysSection80EE') > 0) {
          flagAvail = false;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEA.UsrSection80EEA'), Math.min(150000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'))));
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80EEA.UsrSection80EEA": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEA.Schedule80EEA.TotalInterest80EEA');
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80EEB.Schedule80EEB.TotalInterest80EEB": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEB.Schedule80EEB.Schedule80EEBDtls');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "Interest80EEB")) {
              sum += tempElem1.Interest80EEB;
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80EEB.SysSection80EEB": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          sum = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEB.UsrSection80EEB'), Math.min(150000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'))));
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80EEB.UsrSection80EEB": elem => {
        var sum = 0.0;
        sum += this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEB.Schedule80EEB.TotalInterest80EEB');
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.AddressDetail.StateCode": elem => {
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
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.AddressDetail.PinCode') != "") {
          return this.jsonService.getSpecialEnumValue("state", this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.AddressDetail.PinCode'));
        }
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.DonationEntitled_Dummy1": elem => {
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
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.DonationType_Dummy1') == "100Y" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.DonationType_Dummy1') == "100N") {
          return "100";
        } else {
          return "50";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.GrpAmt.DonationAmt": elem => {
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
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.GrpAmt.DonationAmtCash') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.GrpAmt.DonationAmtOtherMode');
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.GrpAmt.EligibleDonationAmt": elem => {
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
        var factor = 1.0;
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.DonationType_Dummy1') == "50Y" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.DonationType_Dummy1') == "50N") {
          factor = 0.5;
        }
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.GrpAmt.DonationAmtCash') <= 2000) {
          sum += this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.GrpAmt.DonationAmtCash') * factor;
        }
        sum += this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.GrpAmt.DonationAmtOtherMode') * factor;
        sum = Math.min(sum, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, 0);
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.GrpAmt.IFSCCode": elem => {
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
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.GrpAmt.DonationAmtOtherMode') <= 0) {
          return "";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.GrpAmt.TransactionRefNum": elem => {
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
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.GrpAmt.DonationAmtOtherMode') <= 0) {
          return "";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.QualifyingLimit_Dummy1": elem => {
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
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.DonationType_Dummy1') == "100Y" || this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan.' + selfIndex.toString() + '.DonationType_Dummy1') == "50Y") {
          return "Y";
        } else {
          return "N";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.AllDonationsTotal.TotalDonationsUs80G": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100Percent.TotDon100Percent') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentNoApprReqd.TotDon50PercentNoApprReqd') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100PercentApprReqd.TotDon100PercentApprReqd') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentApprReqd.TotDon50PercentApprReqd');
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.AllDonationsTotal.TotalDonationsUs80GCash": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100Percent.TotDon100PercentCash') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentNoApprReqd.TotDon50PercentNoApprReqdCash') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100PercentApprReqd.TotDon100PercentApprReqdCash') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentApprReqd.TotDon50PercentApprReqdCash');
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.AllDonationsTotal.TotalDonationsUs80GOtherMode": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100Percent.TotDon100PercentOtherMode') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentNoApprReqd.TotDon50PercentNoApprReqdOtherMode') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100PercentApprReqd.TotDon100PercentApprReqdOtherMode') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentApprReqd.TotDon50PercentApprReqdOtherMode');
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.AllDonationsTotal.TotalEligibleDonationsUs80G": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100Percent.TotEligibleDon100Percent') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentNoApprReqd.TotEligibleDon50Percent') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100PercentApprReqd.TotEligibleDon100PercentApprReqd') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentApprReqd.TotEligibleDon50PercentApprReqd');
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100Percent.TotDon100Percent": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "100N") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmt")) {
                  sum += arr80G.GrpAmt.DonationAmt;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100Percent.TotDon100PercentCash": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "100N") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmtCash")) {
                  sum += arr80G.GrpAmt.DonationAmtCash;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100Percent.TotDon100PercentOtherMode": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "100N") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmtOtherMode")) {
                  sum += arr80G.GrpAmt.DonationAmtOtherMode;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100Percent.TotEligibleDon100Percent": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "100N") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "EligibleDonationAmt")) {
                  sum += arr80G.GrpAmt.EligibleDonationAmt;
                }
              }
            }
          }
        }
        return Math.min(Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')), sum);
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100PercentApprReqd.TotDon100PercentApprReqd": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "100Y") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmt")) {
                  sum += arr80G.GrpAmt.DonationAmt;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100PercentApprReqd.TotDon100PercentApprReqdCash": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "100Y") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmtCash")) {
                  sum += arr80G.GrpAmt.DonationAmtCash;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100PercentApprReqd.TotDon100PercentApprReqdOtherMode": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "100Y") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmtOtherMode")) {
                  sum += arr80G.GrpAmt.DonationAmtOtherMode;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100PercentApprReqd.TotEligibleDon100PercentApprReqd": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "100Y") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "EligibleDonationAmt")) {
                  sum += arr80G.GrpAmt.EligibleDonationAmt;
                }
              }
            }
          }
        }
        var adj = 0.0;
        adj = .1 * Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome') - (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.SysSection80C') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCC.SysSection80CCC') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCH.SysSection80CCH') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1.SysSection80CCDEmployeeOrSE') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1B.SysSection80CCD1B') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD2.SysSection80CCDEmployer') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.SysSection80D') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.SysSection80DD') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.SysSection80DDB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80E.SysSection80E') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EE.SysSection80EE') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEA.SysSection80EEA') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEB.SysSection80EEB') + Math.min(60000, this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GG.UsrSection80GG'), Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'))) + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.SysSection80GGC') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTA.SysSection80TTA') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTB.SysSection80TTB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.SysSection80U')));
        return Math.min(adj, sum);
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentApprReqd.TotDon50PercentApprReqd": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "50Y") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmt")) {
                  sum += arr80G.GrpAmt.DonationAmt;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentApprReqd.TotDon50PercentApprReqdCash": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "50Y") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmtCash")) {
                  sum += arr80G.GrpAmt.DonationAmtCash;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentApprReqd.TotDon50PercentApprReqdOtherMode": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "50Y") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmtOtherMode")) {
                  sum += arr80G.GrpAmt.DonationAmtOtherMode;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentApprReqd.TotEligibleDon50PercentApprReqd": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "50Y") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "EligibleDonationAmt")) {
                  sum += arr80G.GrpAmt.EligibleDonationAmt;
                }
              }
            }
          }
        }
        var adj = 0.0;
        adj = .1 * Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome') - (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.SysSection80C') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCC.SysSection80CCC') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCH.SysSection80CCH') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1.SysSection80CCDEmployeeOrSE') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1B.SysSection80CCD1B') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD2.SysSection80CCDEmployer') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.SysSection80D') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.SysSection80DD') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.SysSection80DDB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80E.SysSection80E') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EE.SysSection80EE') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEA.SysSection80EEA') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEB.SysSection80EEB') + Math.min(60000, this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GG.UsrSection80GG'), Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'))) + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.SysSection80GGC') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTA.SysSection80TTA') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTB.SysSection80TTB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.SysSection80U')));
        adj = Math.max(0, (adj - this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100PercentApprReqd.TotEligibleDon100PercentApprReqd')) * 0.5);
        return Math.min(adj, sum);
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentNoApprReqd.TotDon50PercentNoApprReqd": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "50N") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmt")) {
                  sum += arr80G.GrpAmt.DonationAmt;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentNoApprReqd.TotDon50PercentNoApprReqdCash": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "50N") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmtCash")) {
                  sum += arr80G.GrpAmt.DonationAmtCash;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentNoApprReqd.TotDon50PercentNoApprReqdOtherMode": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "50N") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "DonationAmtOtherMode")) {
                  sum += arr80G.GrpAmt.DonationAmtOtherMode;
                }
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentNoApprReqd.TotEligibleDon50Percent": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.DoneeWithPan');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            var arr80G = tempElem1;
            if (arr80G.DonationType_Dummy1 == "50N") {
              if (this.jsonService.checkProperty(arr80G, "GrpAmt")) {
                if (this.jsonService.checkProperty(arr80G.GrpAmt, "EligibleDonationAmt")) {
                  sum += arr80G.GrpAmt.EligibleDonationAmt;
                }
              }
            }
          }
        }
        return Math.min(sum, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
      },
"Total_Deductions.ScheduleVIA.Sec80G.SysSection80G": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.AllDonationsTotal.TotalEligibleDonationsUs80G');
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80G.TotEligibleDon100PercentApprReqd_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100PercentApprReqd.TotEligibleDon100PercentApprReqd');
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80G.TotEligibleDon100Percent_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don100Percent.TotEligibleDon100Percent');
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80G.TotEligibleDon50PercentApprReqd_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentApprReqd.TotEligibleDon50PercentApprReqd');
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80G.TotEligibleDon50Percent_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.Don50PercentNoApprReqd.TotEligibleDon50Percent');
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80G.UsrSection80G_Unused": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.Schedule80GAllinOne.Total_Donations.AllDonationsTotal.TotalEligibleDonationsUs80G');
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80GG.SysSection80GG": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          var flag10_13A = false;
          var fixed = 0.0;
          var calculated = 0.0;
          var deductionsExcept80GG = 0.0;
          var tempArr1 = this.jsonService.getData('Gross_Total_Income.Income_From_Salary.AllwncExemptUs10Dtls');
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
          deductionsExcept80GG = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.SysSection80C') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCC.SysSection80CCC') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1.SysSection80CCDEmployeeOrSE') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1B.SysSection80CCD1B') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD2.SysSection80CCDEmployer') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.SysSection80D') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.SysSection80DD') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.SysSection80DDB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80E.SysSection80E') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EE.SysSection80EE') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEA.SysSection80EEA') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEB.SysSection80EEB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.SysSection80G') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.SysSection80GGC') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTA.SysSection80TTA') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTB.SysSection80TTB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.SysSection80U');
          calculated = Math.max(0, 0.25 * (this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome') - deductionsExcept80GG));
          sum = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GG.UsrSection80GG'), fixed, calculated, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.ContributionAmountGrp.DonationAmt": elem => {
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
        sum += this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.ContributionAmountGrp.DonationAmtCash') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.ContributionAmountGrp.DonationAmtOtherMode');
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.EligibleDonationAmt": elem => {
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
        sum += this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.ContributionAmountGrp.DonationAmtOtherMode');
        sum = Math.min(sum, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.IFSCCode": elem => {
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
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.ContributionAmountGrp.DonationAmtOtherMode') <= 0) {
          return "";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.PoliticalPartyName": elem => {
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
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.ContributionAmountGrp.DonationAmtOtherMode') <= 0 && this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.ContributionAmountGrp.DonationAmtCash') <= 0) {
          return "";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.PoliticalPartyPAN": elem => {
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
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.ContributionAmountGrp.DonationAmtOtherMode') <= 0 && this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.ContributionAmountGrp.DonationAmtCash') <= 0) {
          return "";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.TransactionRefNum": elem => {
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
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails.' + selfIndex.toString() + '.ContributionAmountGrp.DonationAmtOtherMode') <= 0) {
          return "";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.TotalDonationAmtCash80GGC": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "ContributionAmountGrp")) {
              if (this.jsonService.checkProperty(tempElem1.ContributionAmountGrp, "DonationAmtCash")) {
                sum += tempElem1.ContributionAmountGrp.DonationAmtCash;
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.TotalDonationAmtOtherMode80GGC": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "ContributionAmountGrp")) {
              if (this.jsonService.checkProperty(tempElem1.ContributionAmountGrp, "DonationAmtOtherMode")) {
                sum += tempElem1.ContributionAmountGrp.DonationAmtOtherMode;
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.TotalDonationsUs80GGC": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "ContributionAmountGrp")) {
              if (this.jsonService.checkProperty(tempElem1.ContributionAmountGrp, "DonationAmt")) {
                sum += tempElem1.ContributionAmountGrp.DonationAmt;
              }
            }
          }
        }
        return sum;
      },
"Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.TotalEligibleDonationAmt80GGC": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "EligibleDonationAmt")) {
              sum += tempElem1.EligibleDonationAmt;
            }
          }
        }
        return Math.min(sum, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
      },
"Total_Deductions.ScheduleVIA.Sec80GGC.SysSection80GGC": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails');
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
"Total_Deductions.ScheduleVIA.Sec80GGC.UsrSection80GGC": elem => {
        var sum = 0.0;
        var tempArr1 = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.Schedule80GGC.Schedule80GGCDetails');
        if (tempArr1 != undefined) {
          for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
            var tempElem1 = tempArr1[itQ1];
            if (this.jsonService.checkProperty(tempElem1, "ContributionAmountGrp")) {
              if (this.jsonService.checkProperty(tempElem1.ContributionAmountGrp, "DonationAmt")) {
                sum += tempElem1.ContributionAmountGrp.DonationAmt;
              }
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80TTA.SysSection80TTA": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.Profile.DOB') <= "1966-04-01" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if ((this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") && this.jsonService.getData('Personal_Information.Status') == "H") {
          flagAvail = true;
        }
        var hufFlag = true;
        if (this.jsonService.getData('Personal_Information.Status') == "H" && (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N")) {
          hufFlag = false;
        }
        if (flagAvail && hufFlag) {
          var OS_amt_SAV = 0.0;
          var tempArr1 = this.jsonService.getData('Gross_Total_Income.Income_From_OS.OthersIncDtlsOthSrc');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arrOS = tempElem1;
              if (arrOS.Grp3.OthSrcNatureDesc == "SAV") {
                if (this.jsonService.checkProperty(arrOS, "Grp3")) {
                  if (this.jsonService.checkProperty(arrOS.Grp3, "OthSrcOthAmount")) {
                    OS_amt_SAV = arrOS.Grp3.OthSrcOthAmount;
                  }
                }
              }
            }
          }
          sum = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTA.UsrSection80TTA'), OS_amt_SAV, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')), 10000);
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80TTA.UsrSection80TTA": elem => {
        if ((this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.Profile.DOB') <= "1966-04-01" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") && this.jsonService.getData('Personal_Information.Status') != "H") {
          return 0;
        } else {
          return this.jsonService.globalVariables.get("Sec80TTA");
        }
      },
"Total_Deductions.ScheduleVIA.Sec80TTB.SysSection80TTB": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.Profile.DOB') > "1966-04-01" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          var OS_amt_SAV_IFD = 0.0;
          var tempArr1 = this.jsonService.getData('Gross_Total_Income.Income_From_OS.OthersIncDtlsOthSrc');
          if (tempArr1 != undefined) {
            for (let itQ1 = 0; itQ1 < tempArr1.length; itQ1++) {
              var tempElem1 = tempArr1[itQ1];
              var arrOS = tempElem1;
              if (arrOS.Grp3.OthSrcNatureDesc == "SAV" || arrOS.Grp3.OthSrcNatureDesc == "IFD") {
                if (this.jsonService.checkProperty(arrOS, "Grp3")) {
                  if (this.jsonService.checkProperty(arrOS.Grp3, "OthSrcOthAmount")) {
                    OS_amt_SAV_IFD += arrOS.Grp3.OthSrcOthAmount;
                  }
                }
              }
            }
          }
          sum = Math.min(this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTB.UsrSection80TTB'), OS_amt_SAV_IFD, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')), 50000);
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80TTB.UsrSection80TTB": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.Profile.DOB') > "1966-04-01" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          return this.jsonService.globalVariables.get("Sec80TTB");
        }
      },
"Total_Deductions.ScheduleVIA.Sec80U.Schedule80U.DeductionAmount": elem => {
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.Schedule80U.NatureOfDisability') == "1") {
          return Math.min(75000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
        } else if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.Schedule80U.NatureOfDisability') == "2") {
          return Math.min(125000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
        } else {
          return 0;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80U.Schedule80U.Form10IAAckNum": elem => {
        if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.Schedule80U.TypeOfDisability') == "2") {
          return "";
        }
      },
"Total_Deductions.ScheduleVIA.Sec80U.SysSection80U": elem => {
        var sum = 0.0;
        var flagAvail = true;
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          flagAvail = false;
        }
        if (flagAvail) {
          var dropdownAmount = 0.0;
          if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.Schedule80U.NatureOfDisability') == "1") {
            dropdownAmount = 75000;
          }
          if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.Schedule80U.NatureOfDisability') == "2") {
            dropdownAmount = 125000;
          }
          sum = Math.min(dropdownAmount, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
          return sum;
        } else {
          return sum;
        }
      },
"Total_Deductions.ScheduleVIA.Sec80U.UsrSection80U": elem => {
        if (this.jsonService.getData('Personal_Information.Status') == "H" || this.jsonService.getData('Personal_Information.Status') == "F" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          return 0;
        } else {
          if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.Schedule80U.NatureOfDisability') == "1") {
            return Math.min(75000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
          } else if (this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.Schedule80U.NatureOfDisability') == "2") {
            return Math.min(125000, Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome')));
          }
        }
      },
"Total_Deductions.TotChapVIADeduct.DeductUndChapVIA.TotalChapVIADeductions": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD2.SysSection80CCDEmployer') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCH.SysSection80CCH');
          return Math.min(this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'), sum);
        } else {
          sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.SysSection80C') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCC.SysSection80CCC') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1.SysSection80CCDEmployeeOrSE') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1B.SysSection80CCD1B') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD2.SysSection80CCDEmployer') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.SysSection80D') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.SysSection80DD') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.SysSection80DDB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80E.SysSection80E') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EE.SysSection80EE') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEA.SysSection80EEA') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEB.SysSection80EEB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.SysSection80G') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GG.SysSection80GG') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.SysSection80GGC') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTA.SysSection80TTA') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTB.SysSection80TTB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.SysSection80U') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCH.SysSection80CCH');
          return Math.min(this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncome'), sum);
        }
      },
"Total_Deductions.TotChapVIADeduct.UsrDeductUndChapVIA.TotalChapVIADeductions": elem => {
        var sum = 0.0;
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD2.UsrSection80CCDEmployer') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCH.UsrSection80CCH');
        } else {
          sum = this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80C.UsrSection80C') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCC.UsrSection80CCC') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1.UsrSection80CCDEmployeeOrSE') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD1B.UsrSection80CCD1B') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCD2.UsrSection80CCDEmployer') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80D.UsrSection80D') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DD.UsrSection80DD') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80DDB.UsrSection80DDB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80E.UsrSection80E') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EE.UsrSection80EE') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEA.UsrSection80EEA') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80EEB.UsrSection80EEB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80G.UsrSection80G_Unused') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GG.UsrSection80GG') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80GGC.UsrSection80GGC') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTA.UsrSection80TTA') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80TTB.UsrSection80TTB') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80U.UsrSection80U') + this.jsonService.getData('Total_Deductions.ScheduleVIA.Sec80CCH.UsrSection80CCH');
        }
        return sum;
      },
"Total_Tax_Liability.Computatin_of_Tax.EducationCess": elem => {
        var sum = 0.0;
        sum = 0.04 * this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.TaxPayableOnRebate');
        return sum;
      },
"Total_Tax_Liability.Computatin_of_Tax.FeeFurnish234I": elem => {
        var Returnfiledstatus = 0.0;
        var intrstPayUs234I = 0.0;
        Returnfiledstatus = this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec');
        var Dateoffilling = this.jsonService.globalVariables.get("systemDate");
        if (Returnfiledstatus == 17) {
          if (Dateoffilling > "2026-12-31" && Dateoffilling <= "2027-03-31") {
            if (this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') > 500000) {
              intrstPayUs234I = 5000;
            } else {
              intrstPayUs234I = 1000;
            }
          }
        }
        return intrstPayUs234I;
      },
"Total_Tax_Liability.Computatin_of_Tax.GrossTaxLiability": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.TaxPayableOnRebate') + this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.EducationCess');
        return sum;
      },
"Total_Tax_Liability.Computatin_of_Tax.IntrstPayUs234A": elem => {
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
        var UpdatedY = false;
        var Returnfiledstatus = this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec');
        if (Returnfiledstatus == 21) {
          UpdatedY = true;
        }
        var AdditionalTax = 0.0;
        var revisedReturn = false;
        var SysCalculatedNetTaxLiability = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.NetTaxLiability');
        if (Returnfiledstatus == 21) {
          SysCalculatedNetTaxLiability = SysCalculatedNetTaxLiability + AdditionalTax;
        }
        var DueDatefor234A = "2026-08-31";
        var DueDatefor234B = "2026-04-01";
        var Dateoffilling234A = this.jsonService.globalVariables.get("systemDate");
        var Dateoffillingrevised = this.jsonService.getData('Personal_Information.FilingStatus.ReturnDetails.OrigRetFiledDate');
        if (this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 17 || UpdatedY) {
          Dateoffilling234A = Dateoffillingrevised;
          revisedReturn = true;
        }
        var MonthDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(Dateoffilling234A) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234A);
        var YearDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(Dateoffilling234A) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(DueDatefor234A);
        var Delay234A = Math.max(0, MonthDiff + YearDiff * 12);
        var Delay234A_Date = Delay234A;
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
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1966-04-02") >= 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1946-04-02") >= 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        var tempArr1 = this.jsonService.getData('Tax_Paid.ScheduleIT.TaxPayment');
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
        var NetReducedTax = SysCalculatedNetTaxLiability - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS1_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS2_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS3_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        var is234BApplicable = false;
        if (NetReducedTax >= CONST_NET_Limit && this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.AdvanceTax') < CONST_ATP_Limit / 100 * NetReducedTax) {
          is234BApplicable = true;
        }
        ShortFall = Math.max(0, NetReducedTax - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.AdvanceTax'));
        var MonthDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(Dateoffilling) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234B) + 1;
        var YearDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(Dateoffilling) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(DueDatefor234B);
        var Delay = Math.max(0, MonthDiff + YearDiff * 12);
        var InterestDue = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.IntrstPayUs234C');
        var int234F = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.LateFilingFee234F');
        var int234I = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.FeeFurnish234I');
        if (Delay >= 1) {
          currMonth = currMonth + 1;
          Int234BOnPer = ShortFall * 0.01;
          if (xnr == 1) {
            InterestDue = InterestDue + Int234BOnPer;
          }
          if (currMonth == minDelay234A) {
            InterestDue = InterestDue + int234F;
          }
          if (currMonth <= Delay234A && currMonth >= minDelay234A) {
            if (Int234A <= 0) {
              Int234AOnPer = ShortFall * 0.01;
            }
            Int234A = Int234A + Int234AOnPer;
            InterestDue = InterestDue + Int234AOnPer;
          }
          if (SAT1 < InterestDue) {
            InterestDue = InterestDue - SAT1;
            SAT1 = 0;
          } else {
            SAT1 = SAT1 - InterestDue;
            InterestDue = 0;
          }
          ShortFall = Math.max(ShortFall - SAT1, 0);
          Int234B = Int234B + Int234BOnPer;
        }
        if (Delay >= 2) {
          currMonth = currMonth + 1;
          Int234BOnPer = ShortFall * 0.01;
          if (xnr == 1) {
            InterestDue = InterestDue + Int234BOnPer;
          }
          if (currMonth == minDelay234A) {
            InterestDue = InterestDue + int234F;
          }
          if (currMonth <= Delay234A && currMonth >= minDelay234A) {
            if (Int234A <= 0) {
              Int234AOnPer = ShortFall * 0.01;
            }
            Int234A = Int234A + Int234AOnPer;
            InterestDue = InterestDue + Int234AOnPer;
          }
          if (SAT2 < InterestDue) {
            InterestDue = InterestDue - SAT2;
            SAT2 = 0;
          } else {
            SAT2 = SAT2 - InterestDue;
            InterestDue = 0;
          }
          ShortFall = Math.max(ShortFall - SAT2, 0);
          Int234B = Int234B + Int234BOnPer;
        }
        if (Delay >= 3) {
          currMonth = currMonth + 1;
          Int234BOnPer = ShortFall * 0.01;
          if (xnr == 1) {
            InterestDue = InterestDue + Int234BOnPer;
          }
          if (currMonth == minDelay234A) {
            InterestDue = InterestDue + int234F;
          }
          if (currMonth <= Delay234A && currMonth >= minDelay234A) {
            if (Int234A <= 0) {
              Int234AOnPer = ShortFall * 0.01;
            }
            Int234A = Int234A + Int234AOnPer;
            InterestDue = InterestDue + Int234AOnPer;
          }
          if (SAT3 < InterestDue) {
            InterestDue = InterestDue - SAT3;
            SAT3 = 0;
          } else {
            SAT3 = SAT3 - InterestDue;
            InterestDue = 0;
          }
          ShortFall = Math.max(ShortFall - SAT3, 0);
          Int234B = Int234B + Int234BOnPer;
        }
        if (Delay >= 4) {
          var i = 0.0;
          var jan = 10;
          for (i = 4; i <= Delay; i++) {
            currMonth = currMonth + 1;
            Int234BOnPer = ShortFall * 0.01;
            if (xnr == 1) {
              InterestDue = InterestDue + Int234BOnPer;
            }
            if (currMonth <= Delay234A && currMonth >= minDelay234A) {
              Int234AOnPer = ShortFall * 0.01;
              Int234A = Int234A + Int234AOnPer;
              InterestDue = InterestDue + Int234AOnPer;
            }
            if (currMonth == minDelay234A) {
              InterestDue = InterestDue + int234F;
            }
            if (currMonth == jan && revisedReturn) {
              InterestDue = InterestDue + int234I;
            }
            if (i == 4) {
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
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(Dateoffilling, "2026-07-31") <= 0) {
          Int234B = 0;
        }
        var incomeBP = 0;
        incomeBP = this.jsonService.getData('Gross_Total_Income.Income_From_BP.IncChargeableUnderBus');
        if (incomeBP == 0) {
          Int234B = 0;
        }
        if (!is234BApplicable) {
          Int234B = 0;
        }
        var out = Number(itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(Int234A, 0));
        this.jsonService.globalVariables.set("234ACalc", {
          "delay": Delay234A_Date,
          "value": out
        });
        var out1 = this.jsonService.globalVariables.get("234ANew");
        if (this.jsonService.globalVariables.get("234AUpdated")) {
          if (out != out1) {
            this.jsonService.globalVariables.set("234AUpdated", false);
            this.jsonService.globalVariables.set("234ACalc", {
              "delay": Delay234A_Date,
              "value": out1
            });
            return out1;
          } else {
            return;
          }
        }
        return out;
      },
"Total_Tax_Liability.Computatin_of_Tax.IntrstPayUs234B": elem => {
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
        var UpdatedY = false;
        var MonthlyDelay = 0;
        this.jsonService.globalVariables.set("MonthWise234BCalc", undefined);
        this.jsonService.globalVariables.set("234BCalc", undefined);
        var Returnfiledstatus = this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec');
        if (Returnfiledstatus == 21) {
          UpdatedY = true;
        }
        var AdditionalTax = 0.0;
        var SysCalculatedNetTaxLiability = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.NetTaxLiability');
        if (Returnfiledstatus == 21) {
          SysCalculatedNetTaxLiability = SysCalculatedNetTaxLiability + AdditionalTax;
        }
        var DueDatefor234A = "2026-08-31";
        var DueDatefor234B = "2026-04-01";
        var Dateoffilling234A = this.jsonService.globalVariables.get("systemDate");
        var revisedReturn = false;
        var Dateoffillingrevised = this.jsonService.getData('Personal_Information.FilingStatus.ReturnDetails.OrigRetFiledDate');
        if (this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 17 || UpdatedY) {
          Dateoffilling234A = Dateoffillingrevised;
          revisedReturn = true;
        }
        var MonthDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(Dateoffilling234A) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234A);
        var YearDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(Dateoffilling234A) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(DueDatefor234A);
        var Delay234A = Math.max(0, MonthDiff + YearDiff * 12);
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
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1966-04-02") >= 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1946-04-02") >= 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        var tempArr1 = this.jsonService.getData('Tax_Paid.ScheduleIT.TaxPayment');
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
        var NetReducedTax = SysCalculatedNetTaxLiability - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS1_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS2_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS3_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        var is234BApplicable = false;
        if (NetReducedTax >= CONST_NET_Limit && this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.AdvanceTax') < CONST_ATP_Limit / 100 * NetReducedTax) {
          is234BApplicable = true;
        }
        ShortFall = Math.max(0, NetReducedTax - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.AdvanceTax'));
        var MonthDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(Dateoffilling) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234B) + 1;
        var YearDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(Dateoffilling) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(DueDatefor234B);
        var Delay = Math.max(0, MonthDiff + YearDiff * 12);
        var InterestDue = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.IntrstPayUs234C');
        var int234F = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.LateFilingFee234F');
        var int234I = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.FeeFurnish234I');
        if (Delay >= 1) {
          currMonth = currMonth + 1;
          Int234BOnPer = ShortFall * 0.01;
          InterestDue = InterestDue + Int234BOnPer;
          if (currMonth == minDelay234A) {
            InterestDue = InterestDue + int234F;
          }
          if (currMonth <= Delay234A && currMonth >= minDelay234A) {
            if (Int234A <= 0) {
              Int234AOnPer = ShortFall * 0.01;
            }
            Int234A = Int234A + Int234AOnPer;
            InterestDue = InterestDue + Int234AOnPer;
          }
          MonthlyDelay++;
          this.jsonService.appendG("MonthWise234BCalc", {
            "Delay": MonthlyDelay,
            "Shortfall": ShortFall,
            "Int234BThisMonth": Int234BOnPer,
            "SATNext": SAT1
          });
          if (SAT1 < InterestDue) {
            InterestDue = InterestDue - SAT1;
            SAT1 = 0;
          } else {
            SAT1 = SAT1 - InterestDue;
            InterestDue = 0;
          }
          ShortFall = Math.max(ShortFall - SAT1, 0);
          Int234B = Int234B + Int234BOnPer;
        }
        if (Delay >= 2) {
          currMonth = currMonth + 1;
          Int234BOnPer = ShortFall * 0.01;
          InterestDue = InterestDue + Int234BOnPer;
          if (currMonth == minDelay234A) {
            InterestDue = InterestDue + int234F;
          }
          if (currMonth <= Delay234A && currMonth >= minDelay234A) {
            if (Int234A <= 0) {
              Int234AOnPer = ShortFall * 0.01;
            }
            Int234A = Int234A + Int234AOnPer;
            InterestDue = InterestDue + Int234AOnPer;
          }
          MonthlyDelay++;
          this.jsonService.appendG("MonthWise234BCalc", {
            "Delay": MonthlyDelay,
            "Shortfall": ShortFall,
            "Int234BThisMonth": Int234BOnPer,
            "SATNext": SAT2
          });
          if (SAT2 < InterestDue) {
            InterestDue = InterestDue - SAT2;
            SAT2 = 0;
          } else {
            SAT2 = SAT2 - InterestDue;
            InterestDue = 0;
          }
          ShortFall = Math.max(ShortFall - SAT2, 0);
          Int234B = Int234B + Int234BOnPer;
        }
        if (Delay >= 3) {
          currMonth = currMonth + 1;
          Int234BOnPer = ShortFall * 0.01;
          InterestDue = InterestDue + Int234BOnPer;
          if (currMonth == minDelay234A) {
            InterestDue = InterestDue + int234F;
          }
          if (currMonth <= Delay234A && currMonth >= minDelay234A) {
            if (Int234A <= 0) {
              Int234AOnPer = ShortFall * 0.01;
            }
            Int234A = Int234A + Int234AOnPer;
            InterestDue = InterestDue + Int234AOnPer;
          }
          MonthlyDelay++;
          this.jsonService.appendG("MonthWise234BCalc", {
            "Delay": MonthlyDelay,
            "Shortfall": ShortFall,
            "Int234BThisMonth": Int234BOnPer,
            "SATNext": SAT3
          });
          if (SAT3 < InterestDue) {
            InterestDue = InterestDue - SAT3;
            SAT3 = 0;
          } else {
            SAT3 = SAT3 - InterestDue;
            InterestDue = 0;
          }
          ShortFall = Math.max(ShortFall - SAT3, 0);
          Int234B = Int234B + Int234BOnPer;
        }
        if (Delay >= 4) {
          var i = 0.0;
          var jan = 10;
          for (i = 4; i <= Delay; i++) {
            currMonth = currMonth + 1;
            Int234BOnPer = ShortFall * 0.01;
            InterestDue = InterestDue + Int234BOnPer;
            if (currMonth <= Delay234A && currMonth >= minDelay234A) {
              Int234AOnPer = ShortFall * 0.01;
              Int234A = Int234A + Int234AOnPer;
              InterestDue = InterestDue + Int234AOnPer;
            }
            if (currMonth == minDelay234A) {
              InterestDue = InterestDue + int234F;
            }
            if (currMonth == jan && revisedReturn) {
              InterestDue = InterestDue + int234I;
            }
            if (i == 4) {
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
            MonthlyDelay++;
            this.jsonService.appendG("MonthWise234BCalc", {
              "Delay": MonthlyDelay,
              "Shortfall": ShortFall,
              "Int234BThisMonth": Int234BOnPer,
              "SATNext": SATPaid
            });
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
        var status = this.jsonService.getData('Personal_Information.Status');
        var incomeBP = 0;
        incomeBP = this.jsonService.getData('Gross_Total_Income.Income_From_BP.IncChargeableUnderBus');
        if ((xsr == 1 || xssr == 1) && incomeBP == 0 && status == "I") {
          Int234B = 0;
        }
        if (!is234BApplicable) {
          Int234B = 0;
        }
        var MonthWise234BCalc = this.jsonService.globalVariables.get("MonthWise234BCalc");
        var SAT = 0;
        var BalTaxPayable = 0;
        var NumberOfMonths = 0;
        var InterestPayablePerMonth = 0;
        var InterestPayable = 0;
        for (let i = 0; i < (MonthWise234BCalc === null || MonthWise234BCalc === void 0 ? void 0 : MonthWise234BCalc.length); i++) {
          NumberOfMonths++;
          SAT = MonthWise234BCalc[i].SATNext;
          BalTaxPayable = MonthWise234BCalc[i].Shortfall;
          InterestPayablePerMonth = MonthWise234BCalc[i].Int234BThisMonth;
          InterestPayable = InterestPayablePerMonth * NumberOfMonths;
          if (SAT == 0) {
            //after last SAT payment, 
            if (BalTaxPayable == 0) {
              break;
            } else {
              if (i == MonthWise234BCalc.length - 1) {
                this.jsonService.appendG("234BCalc", {
                  "SAT": SAT,
                  "BalTaxPayable": BalTaxPayable,
                  "NumberOfMonths": NumberOfMonths,
                  "InterestPayablePerMonth": InterestPayablePerMonth,
                  "InterestPayable": NumberOfMonths * InterestPayablePerMonth
                });
                NumberOfMonths = 0;
              }
            }
          } else {
            this.jsonService.appendG("234BCalc", {
              "SAT": SAT,
              "BalTaxPayable": BalTaxPayable,
              "NumberOfMonths": NumberOfMonths,
              "InterestPayablePerMonth": InterestPayablePerMonth,
              "InterestPayable": NumberOfMonths * InterestPayablePerMonth
            });
            NumberOfMonths = 0;
          }
        }
        console.log(this.jsonService.globalVariables.get("MonthWise234BCalc"));
        console.log(this.jsonService.globalVariables.get("234BCalc"));
        var out = Number(itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(Int234B, 0));
        var out1 = this.jsonService.globalVariables.get("234BNew");
        if (this.jsonService.globalVariables.get("234BUpdated")) {
          if (out != out1) {
            this.jsonService.globalVariables.set("234BUpdated", false);
            return out1;
          } else {
            return;
          }
        }
        return out;
      },
"Total_Tax_Liability.Computatin_of_Tax.IntrstPayUs234C": elem => {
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
        var Int234C = 0.0;
        var GAT = 0.0;
        var GAT2 = 0.0;
        var GAT3 = 0.0;
        var GAT4 = 0.;
        var GAT5 = 0.0;
        var tempArr1 = this.jsonService.getData('Tax_Paid.ScheduleIT.TaxPayment');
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
        var totincome = this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') - this.jsonService.getData('LTCG112A.LongCap112A');
        var via = this.jsonService.getData('Total_Deductions.TotChapVIADeduct.DeductUndChapVIA.TotalChapVIADeductions');
        var tempArr2 = this.jsonService.getData('Gross_Total_Income.Income_From_OS.OthersIncDtlsOthSrc');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var rootEl = tempElem2;
            if (rootEl.Grp3.OthSrcNatureDesc == "DIV") {
              if (this.jsonService.checkProperty(rootEl, "Grp3")) {
                if (this.jsonService.checkProperty(rootEl.Grp3, "OthSrcOthAmount")) {
                  divinc = rootEl.Grp3.OthSrcOthAmount;
                }
              }
              if (this.jsonService.checkProperty(rootEl, "DividendInc")) {
                if (this.jsonService.checkProperty(rootEl.DividendInc, "DateRange")) {
                  if (this.jsonService.checkProperty(rootEl.DividendInc.DateRange, "Upto15Of6")) {
                    divincq1 = rootEl.DividendInc.DateRange.Upto15Of6;
                  }
                }
              }
              if (this.jsonService.checkProperty(rootEl, "DividendInc")) {
                if (this.jsonService.checkProperty(rootEl.DividendInc, "DateRange")) {
                  if (this.jsonService.checkProperty(rootEl.DividendInc.DateRange, "Upto15Of9")) {
                    divincq2 = rootEl.DividendInc.DateRange.Upto15Of9;
                  }
                }
              }
              if (this.jsonService.checkProperty(rootEl, "DividendInc")) {
                if (this.jsonService.checkProperty(rootEl.DividendInc, "DateRange")) {
                  if (this.jsonService.checkProperty(rootEl.DividendInc.DateRange, "Up16Of9To15Of12")) {
                    divincq3 = rootEl.DividendInc.DateRange.Up16Of9To15Of12;
                  }
                }
              }
              if (this.jsonService.checkProperty(rootEl, "DividendInc")) {
                if (this.jsonService.checkProperty(rootEl.DividendInc, "DateRange")) {
                  if (this.jsonService.checkProperty(rootEl.DividendInc.DateRange, "Up16Of12To15Of3")) {
                    divincq4 = rootEl.DividendInc.DateRange.Up16Of12To15Of3;
                  }
                }
              }
              if (this.jsonService.checkProperty(rootEl, "DividendInc")) {
                if (this.jsonService.checkProperty(rootEl.DividendInc, "DateRange")) {
                  if (this.jsonService.checkProperty(rootEl.DividendInc.DateRange, "Up16Of3To31Of3")) {
                    divincq5 = rootEl.DividendInc.DateRange.Up16Of3To31Of3;
                  }
                }
              }
            }
          }
        }
        var BP_44AD = this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADObject.PersumptiveInc44AD.Grp2.TotPersumptiveInc44AD');
        var BP_44ADA = this.jsonService.getData('Gross_Total_Income.Income_From_BP.P44ADAObject.PersumptiveInc44ADA.TotPersumptiveInc44ADA');
        incQ1 = Math.max(0, Math.min(totincome - BP_44AD - BP_44ADA, divincq1 + OS89Aincq1) + Math.max(0, totincome - divinc - OS89Ainc - BP_44AD - BP_44ADA));
        incQ2 = Math.max(0, Math.min(totincome - BP_44AD - BP_44ADA - Math.max(divincq1 + OS89Aincq1 - via, 0), divincq2 + OS89Aincq2) + incQ1);
        incQ3 = Math.max(0, Math.min(totincome - BP_44AD - BP_44ADA - Math.max(divincq1 + divincq2 + OS89Aincq1 + OS89Aincq2 - via, 0), divincq3 + OS89Aincq3) + incQ2);
        incQ4 = Math.max(0, Math.min(totincome - BP_44AD - BP_44ADA - Math.max(divincq1 + divincq2 + divincq3 + OS89Aincq1 + OS89Aincq2 + OS89Aincq3 - via, 0), divincq4 + OS89Aincq4) + incQ3 + BP_44AD + BP_44ADA);
        incQ5 = Math.max(0, Math.min(totincome - BP_44AD - BP_44ADA - Math.max(divincq1 + divincq2 + divincq3 + divincq4 + OS89Aincq1 + OS89Aincq2 + OS89Aincq3 + OS89Aincq4 - via, 0), divincq5 + OS89Aincq5) + incQ4);
        var xssr = 0;
        var xsr = 0;
        var xnr = 0;
        xssr = xssr * 1;
        xsr = xsr * 1;
        xnr = xnr * 1;
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1966-04-02") >= 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1946-04-02") >= 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        if (status == "H" || res == "NRI") {
          xnr = 1;
        }
        var txn = 0.0;
        var status = this.jsonService.getData('Personal_Information.Status');
        var res = "RES";
        var aggregateInc = incQ1;
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        if (status == "F") {
          txn = Math.max(0, (aggregateInc - 0) * 30 / 100);
        }
        taxq1 = txn;
        taxq1 = Math.max(0, taxq1 - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A'));
        taxq1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq1 * 1.04, 0);
        GAT = taxq1 - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS1_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS2_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS3_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        G1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT * 15 / 100, 0);
        Y1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round((G1 - H1) * 3 / 100, 0);
        if (H1 >= itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT * 12 / 100, 0)) {
          Y1 = 0;
        }
        Y1 = Math.max(0, Y1);
        aggregateInc = incQ2;
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        if (status == "F") {
          txn = Math.max(0, (aggregateInc - 0) * 30 / 100);
        }
        taxq2 = txn;
        taxq2 = Math.max(0, taxq2 - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A'));
        taxq2 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq2 * 1.04, 0);
        GAT2 = taxq2 - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS1_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS2_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS3_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        G2 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT2 * 45 / 100, 0);
        Y2 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round((G2 - H1 - H2) * 3 / 100, 0);
        if (H1 + H2 >= itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT2 * 36 / 100, 0)) {
          Y2 = 0;
        }
        Y2 = Math.max(0, Y2);
        aggregateInc = incQ3;
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        if (status == "F") {
          txn = Math.max(0, (aggregateInc - 0) * 30 / 100);
        }
        taxq3 = txn;
        taxq3 = Math.max(0, taxq3 - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A'));
        taxq3 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq3 * 1.04, 0);
        GAT3 = taxq3 - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS1_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS2_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS3_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        G3 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT3 * 75 / 100, 0);
        Y3 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round((G3 - H1 - H2 - H3) * 3 / 100, 0);
        Y3 = Math.max(0, Y3);
        aggregateInc = incQ4;
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        if (status == "F") {
          txn = Math.max(0, (aggregateInc - 0) * 30 / 100);
        }
        taxq4 = txn;
        taxq4 = Math.max(0, taxq4 - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A'));
        taxq4 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq4 * 1.04, 0);
        GAT4 = taxq4 - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS1_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS2_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS3_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        G4 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT4 * 100 / 100, 0);
        Y4 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round((G4 - H1 - H2 - H3 - H4) * 1 / 100, 0);
        Y4 = Math.max(0, Y4);
        aggregateInc = incQ5;
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        if (status == "F") {
          txn = Math.max(0, (aggregateInc - 0) * 30 / 100);
        }
        taxq5 = txn;
        taxq5 = Math.max(0, taxq5 - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A'));
        taxq5 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq5 * 1.04, 0);
        GAT5 = taxq5 - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS1_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS2_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS3_Extra1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        G5 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT5 * 100 / 100, 0);
        G5 = G5 - G4;
        var excessPaid = Math.max(0, H1 + H2 + H3 + H4 - G4);
        Y5 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round((G5 - excessPaid - H5) * 1 / 100, 0);
        Y5 = Math.max(0, Y5);
        Int234C = Y1 + Y2 + Y3 + Y4 + Y5;
        this.jsonService.globalVariables.set("234CCalc", {
          "234C_Q1": {
            "AmountPayable": G1,
            "AmtPaid": H1,
            "Shortfall": G1 - H1,
            "RateOfInterest": 3,
            "Interest": Y1
          },
          "234C_Q2": {
            "AmountPayable": G2,
            "AmtPaid": H1 + H2,
            "Shortfall": G2 - H1 - H2,
            "RateOfInterest": 3,
            "Interest": Y2
          },
          "234C_Q3": {
            "AmountPayable": G3,
            "AmtPaid": H1 + H2 + H3,
            "Shortfall": G3 - H1 - H2 - H3,
            "RateOfInterest": 3,
            "Interest": Y3
          },
          "234C_Q4": {
            "AmountPayable": G4,
            "AmtPaid": H1 + H2 + H3 + H4,
            "Shortfall": G4 - H1 - H2 - H3 - H4,
            "RateOfInterest": 1,
            "Interest": Y4
          },
          "234C_Q5": {
            "AmountPayable": G5,
            "AmtPaid": H5,
            "Shortfall": G5 - excessPaid - H5,
            "RateOfInterest": 1,
            "Interest": Y5
          }
        });
        var status = this.jsonService.getData('Personal_Information.Status');
        console.log(this.jsonService.globalVariables.get("234CCalc"));
        var incomeBP = 0;
        var SysCalculatedNetTaxLiability = 0.0;
        SysCalculatedNetTaxLiability = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.NetTaxLiability');
        var tcsamtused = 0.0;
        tcsamtused = this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        var tdsamtused = 0.0;
        tdsamtused = this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS_Unused1');
        incomeBP = this.jsonService.getData('Gross_Total_Income.Income_From_BP.IncChargeableUnderBus');
        if ((xsr == 1 || xssr == 1) && incomeBP == 0 && status == "I") {
          Int234C = 0;
        }
        if (xnr == 0 && status == "I" && incomeBP == 0) {
          Int234C = 0;
        }
        if (SysCalculatedNetTaxLiability - (tdsamtused + tcsamtused) < 10000) {
          Int234C = 0;
        }
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(Int234C, 0);
      },
"Total_Tax_Liability.Computatin_of_Tax.LateFilingFee234F": elem => {
        var Returnfiledstatus = 0.0;
        var intrstPayUs234F = 0.0;
        intrstPayUs234F = 5000;
        Returnfiledstatus = this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec');
        var Noofdays_verification = 0.0;
        Noofdays_verification = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.globalVariables.get("systemDate"), "2026-08-31");
        var Noofdays_verification1 = 0.0;
        Noofdays_verification1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.globalVariables.get("systemDate"), "2026-12-31");
        var UpdatedY = false;
        var UpdatedN = false;
        var Noofdays_OrigRetfileddate = 0.0;
        if (Returnfiledstatus == 17 || Returnfiledstatus == 18 || UpdatedY) {
          Noofdays_OrigRetfileddate = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.FilingStatus.ReturnDetails.OrigRetFiledDate'), "2026-08-31");
        } else if (Returnfiledstatus == 19) {
          Noofdays_OrigRetfileddate = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.FilingStatus.ReturnDetails.OrigRetFiledDate'), "2026-08-31");
          intrstPayUs234F = 0;
        }
        if (Returnfiledstatus == 14 || Returnfiledstatus == 15 || Returnfiledstatus == 16 || Returnfiledstatus == 20 || Noofdays_verification <= 0) {
          intrstPayUs234F = 0;
        } else if ((Returnfiledstatus == 13 || Returnfiledstatus == 11 || Returnfiledstatus == 12 || UpdatedN) && this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') <= 500000) {
          intrstPayUs234F = 1000;
        } else if ((Returnfiledstatus == 13 || Returnfiledstatus == 11 || Returnfiledstatus == 12 || UpdatedN) && this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') > 500000 && Noofdays_verification > 0 && Noofdays_verification1 <= 0) {
          intrstPayUs234F = 5000;
        } else if ((Returnfiledstatus == 17 || Returnfiledstatus == 18 || UpdatedY) && Noofdays_OrigRetfileddate <= 0) {
          intrstPayUs234F = 0;
        } else if ((Returnfiledstatus == 17 || Returnfiledstatus == 18 || UpdatedY) && this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') <= 500000) {
          intrstPayUs234F = 1000;
        } else if ((Returnfiledstatus == 17 || Returnfiledstatus == 18 || UpdatedY) && this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') > 500000 && Noofdays_OrigRetfileddate > Noofdays_verification && Noofdays_OrigRetfileddate <= 0) {
          intrstPayUs234F = 5000;
        } else if (Returnfiledstatus == 19 && this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') <= 500000 && Noofdays_OrigRetfileddate > 0) {
          intrstPayUs234F = 1000;
        } else if (Returnfiledstatus == 19 && this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') > 500000 && Noofdays_OrigRetfileddate > 0) {
          intrstPayUs234F = 5000;
        }
        var xssr = 0;
        var xsr = 0;
        var xnr = 0;
        var xntr = 0;
        var Exem_TI = 0;
        // var status = "I"
        var res = "RES";
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          xntr = 1;
        }
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1966-04-01") > 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1946-04-01") > 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        if (this.jsonService.getData('Personal_Information.Status') != "F") {
          if (xntr == 1) {
            Exem_TI = 400000;
          } else {
            Exem_TI = 250000;
            if ((this.jsonService.getData('Personal_Information.Status') == "I" || this.jsonService.getData('Personal_Information.Status') == "H") && (res == "RES" || res == "NOR")) {
              if (xsr == 1) {
                Exem_TI = 300000;
              }
              if (xssr == 1) {
                Exem_TI = 500000;
              }
            }
          }
          if ((this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.GrossTotIncome_Dummy1') || this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncomeIncLTCG112A') || 0) <= Exem_TI && this.jsonService.getData('Personal_Information.FilingStatus.SeventhProvisio139Details.SeventhProvisio139') !== "Y") {
            intrstPayUs234F = 0;
          }
        }
        var out = Number(intrstPayUs234F);
        var out1 = this.jsonService.globalVariables.get("234FNew");
        if (this.jsonService.globalVariables.get("234FUpdated")) {
          if (out != out1) {
            this.jsonService.globalVariables.set("234FUpdated", false);
            return out1;
          } else {
            return;
          }
        }
        return out;
      },
"Total_Tax_Liability.Computatin_of_Tax.NetTaxLiability": elem => {
        var sum = 0.0;
        sum = Math.max(0, itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.GrossTaxLiability') - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Section89'), 0));
        return sum;
      },
"Total_Tax_Liability.Computatin_of_Tax.Rebate87A": elem => {
        var sum = 0.0;
        var totalTaxPayable = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Tax_Pay_Tot_Inc.TotalTaxPayable');
        if (this.jsonService.getData('Personal_Information.Status') == "I") {
          if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
            if (this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') <= 500000) {
              if (this.jsonService.checkProperty(Math, "min")) {
                sum = Math.min(12500, totalTaxPayable);
              }
            }
          } else {
            if (this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') - this.jsonService.getData('LTCG112A.LongCap112A') <= 1200000) {
              if (this.jsonService.checkProperty(Math, "min")) {
                sum = Math.min(60000, totalTaxPayable);
              }
            } else {
              var excessIncome = this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') - this.jsonService.getData('LTCG112A.LongCap112A') - 1200000;
              var payableTax = totalTaxPayable - excessIncome;
              if (payableTax > 0) {
                sum = payableTax;
              }
            }
          }
        }
        return sum;
      },
"Total_Tax_Liability.Computatin_of_Tax.TaxPayableOnRebate": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Tax_Pay_Tot_Inc.TotalTaxPayable') - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A'));
        return sum;
      },
"Total_Tax_Liability.Computatin_of_Tax.Tax_Pay_Tot_Inc.TotalTaxPayable": elem => {
        var xssr = 0;
        var xsr = 0;
        var xnr = 0;
        xssr = xssr * 1;
        xsr = xsr * 1;
        xnr = xnr * 1;
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1966-04-01") > 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1946-04-01") > 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        var txn = 0.0;
        var status = this.jsonService.getData('Personal_Information.Status');
        var res = "RES";
        var aggregateInc = this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') - this.jsonService.getData('LTCG112A.LongCap112A');
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "N" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "Y") {
          this.jsonService.globalVariables.set("TaxCalc", undefined);
          if (aggregateInc > 1000000) {
            this.jsonService.appendG("TaxCalc", {
              "slab": "2.5",
              "value": 12500
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "5",
              "value": 100000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "10",
              "value": (aggregateInc - 1000000) * .3
            });
          } else if (aggregateInc > 500000) {
            this.jsonService.appendG("TaxCalc", {
              "slab": "2.5",
              "value": 12500
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "5",
              "value": (aggregateInc - 500000) * .2
            });
          } else if (aggregateInc > 250000) {
            this.jsonService.appendG("TaxCalc", {
              "slab": "2.5",
              "value": (aggregateInc - 250000) * .05
            });
          }
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              this.jsonService.globalVariables.set("TaxCalc", undefined);
              if (aggregateInc > 1000000) {
                this.jsonService.appendG("TaxCalc", {
                  "slab": "5",
                  "value": 100000
                });
                this.jsonService.appendG("TaxCalc", {
                  "slab": "10",
                  "value": (aggregateInc - 1000000) * .3
                });
              } else if (aggregateInc > 500000) {
                this.jsonService.appendG("TaxCalc", {
                  "slab": "5",
                  "value": (aggregateInc - 500000) * .2
                });
              }
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              this.jsonService.globalVariables.set("TaxCalc", undefined);
              if (aggregateInc > 1000000) {
                this.jsonService.appendG("TaxCalc", {
                  "slab": "3",
                  "value": 10000
                });
                this.jsonService.appendG("TaxCalc", {
                  "slab": "5",
                  "value": 100000
                });
                this.jsonService.appendG("TaxCalc", {
                  "slab": "10",
                  "value": (aggregateInc - 1000000) * .3
                });
              } else if (aggregateInc > 500000) {
                this.jsonService.appendG("TaxCalc", {
                  "slab": "3",
                  "value": 10000
                });
                this.jsonService.appendG("TaxCalc", {
                  "slab": "5",
                  "value": (aggregateInc - 500000) * .2
                });
              } else if (aggregateInc > 300000) {
                this.jsonService.appendG("TaxCalc", {
                  "slab": "3",
                  "value": (aggregateInc - 300000) * .05
                });
              }
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEAEarlierAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYNewRegime') == "Y" || this.jsonService.getData('Personal_Information.FilingStatus.TaxRegimeDetails.F10IEACurrAYOldRegime') == "N") {
          this.jsonService.globalVariables.set("TaxCalc", undefined);
          if (aggregateInc > 2400000) {
            this.jsonService.appendG("TaxCalc", {
              "slab": "4_Y",
              "value": 20000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "8_Y",
              "value": 40000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "12_Y_1",
              "value": 60000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "16_Y",
              "value": 80000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "20_Y",
              "value": 100000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "24_Y",
              "value": (aggregateInc - 2400000) * .3
            });
          } else if (aggregateInc > 2000000) {
            this.jsonService.appendG("TaxCalc", {
              "slab": "4_Y",
              "value": 20000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "8_Y",
              "value": 40000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "12_Y_1",
              "value": 60000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "16_Y",
              "value": 80000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "20_Y",
              "value": (aggregateInc - 2000000) * .25
            });
          } else if (aggregateInc > 1600000) {
            this.jsonService.appendG("TaxCalc", {
              "slab": "4_Y",
              "value": 20000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "8_Y",
              "value": 40000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "12_Y_1",
              "value": 60000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "16_Y",
              "value": (aggregateInc - 1600000) * .20
            });
          } else if (aggregateInc > 1200000) {
            this.jsonService.appendG("TaxCalc", {
              "slab": "4_Y",
              "value": 20000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "8_Y",
              "value": 40000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "12_Y_1",
              "value": (aggregateInc - 1200000) * .15
            });
          } else if (aggregateInc > 800000) {
            this.jsonService.appendG("TaxCalc", {
              "slab": "4_Y",
              "value": 20000
            });
            this.jsonService.appendG("TaxCalc", {
              "slab": "8_Y",
              "value": (aggregateInc - 800000) * .10
            });
          } else if (aggregateInc > 400000) {
            this.jsonService.appendG("TaxCalc", {
              "slab": "4_Y",
              "value": (aggregateInc - 400000) * .05
            });
          }
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        if (status == "F") {
          this.jsonService.globalVariables.set("TaxCalc", undefined);
          this.jsonService.appendG("TaxCalc", {
            "slab": "30_Firm",
            "value": Math.max(0, (aggregateInc - 0) * 30 / 100)
          });
          txn = Math.max(0, (aggregateInc - 0) * 30 / 100);
        }
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(txn, 0);
      },
"Total_Tax_Liability.Computation_of_Income.GrossTotIncome_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncomeIncLTCG112A');
        return sum;
      },
"Total_Tax_Liability.Computation_of_Income.SysTotalChapVIADeductions_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Deductions.TotChapVIADeduct.DeductUndChapVIA.TotalChapVIADeductions');
        return sum;
      },
"Total_Tax_Liability.Computation_of_Income.TotalIncome": elem => {
        var sum = 0.0;
        sum = Math.max(0, this.jsonService.getData('Gross_Total_Income.Grp0.GrossTotIncomeIncLTCG112A') - this.jsonService.getData('Total_Deductions.TotChapVIADeduct.DeductUndChapVIA.TotalChapVIADeductions'));
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(sum, -1);
      },
"Total_Tax_Liability.Total_Int_fee.FeeFurnish234I": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.FeeFurnish234I');
        return sum;
      },
"Total_Tax_Liability.Total_Int_fee.IntrstPayUs234A": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.IntrstPayUs234A');
        return sum;
      },
"Total_Tax_Liability.Total_Int_fee.IntrstPayUs234B": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.IntrstPayUs234B');
        return sum;
      },
"Total_Tax_Liability.Total_Int_fee.IntrstPayUs234C": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.IntrstPayUs234C');
        return sum;
      },
"Total_Tax_Liability.Total_Int_fee.LateFilingFee234F": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.LateFilingFee234F');
        return sum;
      },
"Total_Tax_Liability.Total_Int_fee.TotalIntrstPay": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.IntrstPayUs234A') + this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.IntrstPayUs234B') + this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.IntrstPayUs234C') + this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.LateFilingFee234F') + this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.FeeFurnish234I');
        return sum;
      },
"Total_Tax_Liability.Total_Tax_Fee_Intrst.NetTaxLiability_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.NetTaxLiability');
        return sum;
      },
"Total_Tax_Liability.Total_Tax_Fee_Intrst.TotTaxPlusIntrstPay": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.NetTaxLiability') + this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.TotalIntrstPay');
        return sum;
      },
"Total_Tax_Liability.Total_Tax_Fee_Intrst.TotalIntrstPay_Dummy1": elem => {
        var sum = 0.0;
        sum = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.TotalIntrstPay');
        return sum;
      },
"Verification.Date_Dummy1": elem => {
        var date = this.jsonService.globalVariables.get("systemDate");
        return date;
      }
})
