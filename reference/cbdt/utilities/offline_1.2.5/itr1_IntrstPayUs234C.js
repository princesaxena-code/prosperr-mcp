elem => {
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
        var GAT4 = 0.0;
        var GAT5 = 0.0;
        var tempArr1 = this.jsonService.getData('Tax_Paid.TaxPayments.TaxPayment');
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
        var totincome = this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') - this.jsonService.getData('Gross_Total_Income.ITR1_IncomeDeductions.LTCG112A.LongCap112A');
        var via = this.jsonService.getData('Total_Deductions.TotChapVIADeduct.DeductUndChapVIA.TotalChapVIADeductions');
        var tempArr2 = this.jsonService.getData('Gross_Total_Income.ITR1_IncomeDeductions.Income_From_OS.OthersIncDtlsOthSrc');
        if (tempArr2 != undefined) {
          for (let itQ2 = 0; itQ2 < tempArr2.length; itQ2++) {
            var tempElem2 = tempArr2[itQ2];
            var rootEl = tempElem2;
            if (rootEl.OthSrcNatureDesc == "DIV") {
              if (this.jsonService.checkProperty(rootEl, "OthSrcOthAmount")) {
                divinc = rootEl.OthSrcOthAmount;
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
        incQ1 = Math.min(totincome, divincq1) + Math.max(0, totincome - divinc);
        //fmt.Println("\n dpksopis: incQ1 ",incQ1)
        incQ2 = Math.min(totincome - Math.max(divincq1 - via, 0), divincq2) + incQ1;
        //fmt.Println("\n dpksopis: incQ2 ",incQ2)
        incQ3 = Math.min(totincome - Math.max(divincq1 + divincq2 - via, 0), divincq3) + incQ2;
        //fmt.Println("\n dpksopis: incQ3 ",incQ3)
        incQ4 = Math.min(totincome - Math.max(divincq1 + divincq2 + divincq3 - via, 0), divincq4) + incQ3;
        //fmt.Println("\n dpksopis: incQ4 ",incQ4)
        incQ5 = Math.min(totincome - Math.max(divincq1 + divincq2 + divincq3 + divincq4 - via, 0), divincq5) + incQ4;
        //fmt.Println("\n dpksopis: incQ5 ",incQ5)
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
        var status = "I";
        var res = "RES";
        var aggregateInc = incQ1;
        //fmt.Println("\n 2dpksopis: aggregateInc ",aggregateInc)
        if (this.jsonService.getData('Personal_Information.FilingStatus.OptOutNewTaxRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          //fmt.Println("\n 1dpksopis: txn ",txn) 
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.OptOutNewTaxRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        //fmt.Println("\n 11dpksopis: taxq1 ",taxq1)
        taxq1 = txn;
        taxq1 = Math.max(0, taxq1 - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A'));
        taxq1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq1 * 1.04, 0);
        GAT = taxq1 - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS_Unused1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        G1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT * 15 / 100, 0);
        Y1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round((G1 - H1) * 3 / 100, 0);
        if (H1 >= itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT * 12 / 100, 0)) {
          Y1 = 0;
        }
        Y1 = Math.max(0, Y1);
        //fmt.Println("\n dpksopis: Y1 ",Y1)
        aggregateInc = incQ2;
        if (this.jsonService.getData('Personal_Information.FilingStatus.OptOutNewTaxRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.OptOutNewTaxRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        taxq2 = txn;
        taxq2 = Math.max(0, taxq2 - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A'));
        taxq2 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq2 * 1.04, 0);
        //fmt.Println("\n dpksopis: taxq2 ",taxq2)
        GAT2 = taxq2 - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS_Unused1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        G2 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT2 * 45 / 100, 0);
        Y2 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round((G2 - H1 - H2) * 3 / 100, 0);
        if (H1 + H2 >= itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT2 * 36 / 100, 0)) {
          Y2 = 0;
        }
        Y2 = Math.max(0, Y2);
        //fmt.Println("\n dpksopis: Y2 ",Y2)
        aggregateInc = incQ3;
        if (this.jsonService.getData('Personal_Information.FilingStatus.OptOutNewTaxRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.OptOutNewTaxRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        taxq3 = txn;
        taxq3 = Math.max(0, taxq3 - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A'));
        taxq3 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq3 * 1.04, 0);
        //fmt.Println("\n dpksopis: taxq3 ",taxq3)
        GAT3 = taxq3 - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS_Unused1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        G3 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT3 * 75 / 100, 0);
        Y3 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round((G3 - H1 - H2 - H3) * 3 / 100, 0);
        Y3 = Math.max(0, Y3);
        //fmt.Println("\n dpksopis: Y3 ",Y3)
        aggregateInc = incQ4;
        if (this.jsonService.getData('Personal_Information.FilingStatus.OptOutNewTaxRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.OptOutNewTaxRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        taxq4 = txn;
        taxq4 = Math.max(0, taxq4 - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A'));
        taxq4 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq4 * 1.04, 0);
        GAT4 = taxq4 - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS_Unused1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        G4 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT4 * 100 / 100, 0);
        Y4 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round((G4 - H1 - H2 - H3 - H4) * 1 / 100, 0);
        Y4 = Math.max(0, Y4);
        //fmt.Println("\n dpksopis: Y4 ",Y4)
        aggregateInc = incQ5;
        if (this.jsonService.getData('Personal_Information.FilingStatus.OptOutNewTaxRegime') == "Y") {
          txn = Math.max(0, (aggregateInc - 250000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xssr == 1) {
              txn = Math.max(0, (aggregateInc - 500000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            } else if (xsr == 1) {
              txn = Math.max(0, (aggregateInc - 300000) * 5 / 100) + Math.max(0, (aggregateInc - 500000) * 15 / 100) + Math.max(0, (aggregateInc - 1000000) * 10 / 100);
            }
          }
        }
        if (this.jsonService.getData('Personal_Information.FilingStatus.OptOutNewTaxRegime') == "N") {
          txn = Math.max(0, (aggregateInc - 400000) * 5 / 100) + Math.max(0, (aggregateInc - 800000) * 5 / 100) + Math.max(0, (aggregateInc - 1200000) * 5 / 100) + Math.max(0, (aggregateInc - 1600000) * 5 / 100) + Math.max(0, (aggregateInc - 2000000) * 5 / 100) + Math.max(0, (aggregateInc - 2400000) * 5 / 100);
        }
        taxq5 = txn;
        taxq5 = Math.max(0, taxq5 - this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.Rebate87A'));
        taxq5 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(taxq5 * 1.04, 0);
        GAT5 = taxq5 - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS_Unused1') - this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        G5 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(GAT5 * 100 / 100, 0);
        //fmt.Println("\n 1dpksopis: G5 ",G5)
        G5 = G5 - G4;
        var excessPaid = Math.max(0, H1 + H2 + H3 + H4 - G4);
        Y5 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round((G5 - excessPaid - H5) * 1 / 100, 0);
        Y5 = Math.max(0, Y5);
        //fmt.Println("\n dpksopis: Y5 ",Y5)
        Int234C = Y1 + Y2 + Y3 + Y4 + Y5;
        if ("1966-04-01" > this.jsonService.getData('Personal_Information.Profile.DOB') || "1946-04-01" > this.jsonService.getData('Personal_Information.Profile.DOB')) {
          this.jsonService.globalVariables.set("234CCalc", {
            "234C_Q1": {
              "AmountPayable": 0,
              "AmtPaid": 0,
              "Shortfall": 0,
              "RateOfInterest": 0,
              "Interest": 0
            },
            "234C_Q2": {
              "AmountPayable": 0,
              "AmtPaid": 0,
              "Shortfall": 0,
              "RateOfInterest": 0,
              "Interest": 0
            },
            "234C_Q3": {
              "AmountPayable": 0,
              "AmtPaid": 0,
              "Shortfall": 0,
              "RateOfInterest": 0,
              "Interest": 0
            },
            "234C_Q4": {
              "AmountPayable": 0,
              "AmtPaid": 0,
              "Shortfall": 0,
              "RateOfInterest": 0,
              "Interest": 0
            },
            "234C_Q5": {
              "AmountPayable": 0,
              "AmtPaid": 0,
              "Shortfall": 0,
              "RateOfInterest": 0,
              "Interest": 0
            }
          });
        } else {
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
        }
        if (xnr == 0) {
          Int234C = 0;
        }
        console.log(this.jsonService.globalVariables.get("234CCalc"));
        var SysCalculatedNetTaxLiability = 0.0;
        SysCalculatedNetTaxLiability = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.NetTaxLiability');
        var tcsamtused = 0.0;
        tcsamtused = this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS');
        var tdsamtused = 0.0;
        tdsamtused = this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS_Unused1');
        if (SysCalculatedNetTaxLiability - (tdsamtused + tcsamtused) < 10000) {
          Int234C = 0;
        }
        return itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.round(Int234C, 0);
      }