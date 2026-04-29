window.auditData = {
  "metadata": {
    "framework": "PCIDSS-4.0",
    "mode": "offline",
    "total_controls": 4,
    "generated_by": "[OFFLINE] Local: phi3:mini  |  Online: offline-only",
    "compliant_count": 0,
    "partial_count": 1,
    "non_compliant_count": 3
  },
  "findings": [
    {
      "id": "1.2",
      "name": "Network security controls (NSCs) are configured and maintained.",
      "status": "NON-COMPLIANT",
      "score": 0.3,
      "local_model": "phi3:mini",
      "gaps": [
        "\u2022 - No compliance gap identified in the provided policy evidence regarding Network Security Controls (NSCs). NSC configurations and maintenance are verified through examination of configurations and interviews with responsible personnel as per requirement [LOCAL AUDITOR]. Therefore: **NONE** for this section.",
        "\u2022 - The Incident Response Plan is maintained, classifies incidents by severity, monitors alerts 24/7, escalates high-severity within an hour and conducts post-incident reviews to identify root causes with corrective actions as per requirement [LOCAL AUDITOR]. Therefore: **NONE** for this section.",
        "\u2022 - Cardholder data is not stored in plaintext; PANs are masked, network segmentation isolates the CDE and vulnerability scans along with penetration tests occur quarterly or annually as per requirement [LOCAL AUDITOR]. Default passwords change prior to deployment which aligns well. Therefore: **NONE** for this section."
      ],
      "recommendation": [
        "1. Review the requirement against current documentation.",
        "2. Update policy sections to close identified gaps.",
        "3. Validate changes with an internal audit cycle."
      ],
      "rationale": "[Offline] Score 0.30 based on 2 gap / 0 partial indicators.",
      "references": [
        "Local analysis only \u2014 no online refinement applied."
      ],
      "evidence": [
        "PHI is only accessible to authorized personnel. Access logs must be reviewed monthly. PHI must be encrypted in transit and at rest. BAAs are required with third-party vendors handling PHI. Emergency access procedures are documented and tested yearly.",
        "A formal Incident Response Plan (IRP) shall be maintained. Security incidents are classified by severity. The SOC monitors alerts 24/7. High-severity incidents are escalated within 1 hour. Post-incident reviews identify root causes and corrective actions.",
        "Cardholder data must never be stored in plaintext. PANs must be masked in interfaces. Network segmentation must isolate the Cardholder Data Environment (CDE). Vulnerability scans are conducted quarterly, and penetration tests are performed annually. Default passwords must be changed prior to deployment.",
        "All vendors undergo security risk assessments before onboarding. Vendors handling sensitive data must provide compliance certifications (ISO 27001, SOC 2). Contracts must include security, confidentiality, and breach notification clauses. Vendor performance and risk are reviewed annually.",
        "Each user account must be unique. Privileged accounts are reviewed quarterly. Access rights are revoked within 24 hours of termination. Passwords must: \u2022 Be at least 12 characters \u2022 Meet complexity requirements \u2022 Be changed every 90 days"
      ]
    },
    {
      "id": "2.2",
      "name": "System components are configured securely.",
      "status": "NON-COMPLIANT",
      "score": 0.25,
      "local_model": "phi3:mini",
      "gaps": [
        "\u2022 - No compliance gap identified for system components' secure configuration as per the policy evidence provided. (NONE)",
        "\u2022 - Compliance Gap: Incident Response Plan lacks specificity in terms of severity classification and escalation procedures beyond high-severity incidents within a timeframe, which should be defined clearly to ensure timely responses for all incident types.",
        "\u2022 - No compliance gap identified as PHI access is restricted to authorized personnel with encryption measures both at rest and in transit being mandated by the policy evidence provided. (NONE)"
      ],
      "recommendation": [
        "1. Review the requirement against current documentation.",
        "2. Update policy sections to close identified gaps.",
        "3. Validate changes with an internal audit cycle."
      ],
      "rationale": "[Offline] Score 0.25 based on 3 gap / 0 partial indicators.",
      "references": [
        "Local analysis only \u2014 no online refinement applied."
      ],
      "evidence": [
        "Cardholder data must never be stored in plaintext. PANs must be masked in interfaces. Network segmentation must isolate the Cardholder Data Environment (CDE). Vulnerability scans are conducted quarterly, and penetration tests are performed annually. Default passwords must be changed prior to deployment.",
        "A formal Incident Response Plan (IRP) shall be maintained. Security incidents are classified by severity. The SOC monitors alerts 24/7. High-severity incidents are escalated within 1 hour. Post-incident reviews identify root causes and corrective actions.",
        "PHI is only accessible to authorized personnel. Access logs must be reviewed monthly. PHI must be encrypted in transit and at rest. BAAs are required with third-party vendors handling PHI. Emergency access procedures are documented and tested yearly.",
        "Each user account must be unique. Privileged accounts are reviewed quarterly. Access rights are revoked within 24 hours of termination. Passwords must: \u2022 Be at least 12 characters \u2022 Meet complexity requirements \u2022 Be changed every 90 days",
        "All vendors undergo security risk assessments before onboarding. Vendors handling sensitive data must provide compliance certifications (ISO 27001, SOC 2). Contracts must include security, confidentiality, and breach notification clauses. Vendor performance and risk are reviewed annually."
      ]
    },
    {
      "id": "3.2",
      "name": "Storage of account data is kept to a minimum.",
      "status": "PARTIALLY COMPLIANT",
      "score": 0.55,
      "local_model": "phi3:mini",
      "gaps": [
        "\u2022 NONE - The provided policy evidence indicates compliance with the requirement for minimum account data storage through various controls such as masking PANs in interfaces (Policy Evidence: Cardholder data must never be stored in plaintext.), regular security assessments of vendors and contractual obligations, unique user accounts policies including privilege reviews and access rights revocation timelines. Additionally, the policy on encryption for Protected Health Information (PHI) aligns with keeping sensitive account information securely managed both at rest and during transit. The formal Incident Response Plan is also in place as per SOC monitoring practices described."
      ],
      "recommendation": [
        "1. Review the requirement against current documentation.",
        "2. Update policy sections to close identified gaps.",
        "3. Validate changes with an internal audit cycle."
      ],
      "rationale": "[Offline] Score 0.55 based on 1 gap / 0 partial indicators.",
      "references": [
        "Local analysis only \u2014 no online refinement applied."
      ],
      "evidence": [
        "Cardholder data must never be stored in plaintext. PANs must be masked in interfaces. Network segmentation must isolate the Cardholder Data Environment (CDE). Vulnerability scans are conducted quarterly, and penetration tests are performed annually. Default passwords must be changed prior to deployment.",
        "Each user account must be unique. Privileged accounts are reviewed quarterly. Access rights are revoked within 24 hours of termination. Passwords must: \u2022 Be at least 12 characters \u2022 Meet complexity requirements \u2022 Be changed every 90 days",
        "All vendors undergo security risk assessments before onboarding. Vendors handling sensitive data must provide compliance certifications (ISO 27001, SOC 2). Contracts must include security, confidentiality, and breach notification clauses. Vendor performance and risk are reviewed annually.",
        "PHI is only accessible to authorized personnel. Access logs must be reviewed monthly. PHI must be encrypted in transit and at rest. BAAs are required with third-party vendors handling PHI. Emergency access procedures are documented and tested yearly.",
        "A formal Incident Response Plan (IRP) shall be maintained. Security incidents are classified by severity. The SOC monitors alerts 24/7. High-severity incidents are escalated within 1 hour. Post-incident reviews identify root causes and corrective actions."
      ]
    },
    {
      "id": "8.3",
      "name": "Multi-factor authentication (MFA) is implemented.",
      "status": "NON-COMPLIANT",
      "score": 0.25,
      "local_model": "phi3:mini",
      "gaps": [
        "\u2022 - MFA is not explicitly mentioned for all non-console administrative access to the CDE or remote access scenarios beyond general statements about security measures; specific controls and timelines are lacking (e.g., \"MFA must be implemented within a certain timeframe\").",
        "\u2022 - The requirement that PHI should only be accessible by authorized personnel is not backed up with evidence of enforced unique user accounts, regular privilege reviews for those accounts, or immediate revocation procedures upon termination as stated in the policy.",
        "\u2022 - There's no mention about encryption standards specifically required to protect data at rest within this context; while PHI must be encrypted during transit and access logs reviewed monthly are noted, there is a gap regarding end-to-end protection of stored sensitive information (PHI)."
      ],
      "recommendation": [
        "1. Review the requirement against current documentation.",
        "2. Update policy sections to close identified gaps.",
        "3. Validate changes with an internal audit cycle."
      ],
      "rationale": "[Offline] Score 0.25 based on 3 gap / 0 partial indicators.",
      "references": [
        "Local analysis only \u2014 no online refinement applied."
      ],
      "evidence": [
        "Cardholder data must never be stored in plaintext. PANs must be masked in interfaces. Network segmentation must isolate the Cardholder Data Environment (CDE). Vulnerability scans are conducted quarterly, and penetration tests are performed annually. Default passwords must be changed prior to deployment.",
        "PHI is only accessible to authorized personnel. Access logs must be reviewed monthly. PHI must be encrypted in transit and at rest. BAAs are required with third-party vendors handling PHI. Emergency access procedures are documented and tested yearly.",
        "Each user account must be unique. Privileged accounts are reviewed quarterly. Access rights are revoked within 24 hours of termination. Passwords must: \u2022 Be at least 12 characters \u2022 Meet complexity requirements \u2022 Be changed every 90 days",
        "A formal Incident Response Plan (IRP) shall be maintained. Security incidents are classified by severity. The SOC monitors alerts 24/7. High-severity incidents are escalated within 1 hour. Post-incident reviews identify root causes and corrective actions.",
        "All vendors undergo security risk assessments before onboarding. Vendors handling sensitive data must provide compliance certifications (ISO 27001, SOC 2). Contracts must include security, confidentiality, and breach notification clauses. Vendor performance and risk are reviewed annually."
      ]
    }
  ]
};