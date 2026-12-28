elem => {
        var Returnfiledstatus = 0.0;
        var intrstPayUs234F = 0.0;
        intrstPayUs234F = 5000;
        Returnfiledstatus = this.jsonService.getData('Personal_Information.FilingStatus.ReturnFileSec');
        var Noofdays_verification = 0.0;
        Noofdays_verification = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.globalVariables.get("systemDate"), "2026-07-31");
        var Noofdays_verification1 = 0.0;
        Noofdays_verification1 = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.globalVariables.get("systemDate"), "2026-12-31");
        var UpdatedY = false;
        var UpdatedN = false;
        var Noofdays_OrigRetfileddate = 0.0;
        if (Returnfiledstatus == 17 || Returnfiledstatus == 18 || UpdatedY) {
          Noofdays_OrigRetfileddate = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.FilingStatus.ReceiptDate.OrigRetFiledDate'), "2026-07-31");
        } else if (Returnfiledstatus == 19) {
          Noofdays_OrigRetfileddate = itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.FilingStatus.ReceiptDate.OrigRetFiledDate'), "2026-07-31");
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
        var status = "I";
        var res = "RES";
        if (this.jsonService.getData('Personal_Information.FilingStatus.OptOutNewTaxRegime') == "N") {
          xntr = 1;
        }
        if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1966-04-01") > 0) {
          xnr = 1;
        } else if (itr_shared__WEBPACK_IMPORTED_MODULE_2__.JSONService.dateDiff(this.jsonService.getData('Personal_Information.Profile.DOB'), "1946-04-01") > 0) {
          xsr = 1;
        } else {
          xssr = 1;
        }
        if (xntr == 1) {
          Exem_TI = 400000;
        } else {
          Exem_TI = 250000;
          if (status == "I" && (res == "RES" || res == "NOR")) {
            if (xsr == 1) {
              Exem_TI = 300000;
            }
            if (xssr == 1) {
              Exem_TI = 500000;
            }
          }
        }
        //if (this.jsonService.getData('Total_Tax_Liability.Computation_of_Income.TotalIncome') <= Exem_TI) {
        if (this.jsonService.getData('Gross_Total_Income.ITR1_IncomeDeductions.Group.GrossTotIncomeIncLTCG112A') <= Exem_TI && this.jsonService.getData('Personal_Information.FilingStatus.SeventhProvisio139') == "N") {
          intrstPayUs234F = 0;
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
      }