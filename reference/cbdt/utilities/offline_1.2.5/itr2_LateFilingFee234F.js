elem => {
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
      }