elem => {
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
        var SysCalculatedNetTaxLiability = this.jsonService.getData('Total_Tax_Liability.Computatin_of_Tax.NetTaxLiability');
        if (Returnfiledstatus == 21) {
          SysCalculatedNetTaxLiability = SysCalculatedNetTaxLiability + AdditionalTax;
        }
        var DueDatefor234A = "2026-07-31";
        var DueDatefor234B = "2026-04-01";
        var Dateoffilling234A = this.jsonService.globalVariables.get("systemDate");
        var Dateoffillingrevised = this.jsonService.getData('Personal_Information.FilingStatus.ReceiptDate.OrigRetFiledDate');
        var revisedreturn = false;
        if (this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 17 || UpdatedY) {
          Dateoffilling234A = Dateoffillingrevised;
          revisedreturn = true;
        } else if (this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec') == 18) {
          Dateoffilling234A = Dateoffillingrevised;
        }
        var MonthDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(Dateoffilling234A) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234A);
        var YearDiff = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(Dateoffilling234A) - itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.year(DueDatefor234A);
        var Delay234A = Math.max(0, MonthDiff + YearDiff * 12);
        var Delay234A_Date = Delay234A;
        var monthDueDate234A = Number(itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.month(DueDatefor234A));
        var minDelay234A = Math.min(Delay234A, 1);
        if (Delay234A > 0) {
          Delay234A = Delay234A + monthDueDate234A - 3;
          minDelay234A = minDelay234A + monthDueDate234A - 3;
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
        var tempArr1 = this.jsonService.getData('Tax_Paid.TaxPayments.TaxPayment');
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
            if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-02-01") >= 0 && itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(arr.DateDep, "2028-02-28") <= 0) {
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
        var NetReducedTax = SysCalculatedNetTaxLiability - (this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS1_Extra1') + this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS2_Extra1') + this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TDS3_Extra1') + this.jsonService.getData('TaxSummaryDetails.Calculation_Taxable_Payable.TTP_Summary.TCS'));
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
        var int234I = this.jsonService.getData('Total_Tax_Liability.Total_Int_fee.FeeFurnish234I');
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
          var i = 0;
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
            if (currMonth == jan && revisedreturn) {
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
        var incomeBP = 0;
        incomeBP = 0;
        if (xnr == 0 && incomeBP == 0) {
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
      }