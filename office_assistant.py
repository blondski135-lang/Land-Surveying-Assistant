#!/usr/bin/env python3
"""
Digital Office Assistant for Land Surveying
A tool to help write emails, contracts, and draft surveys.
"""

import sys
from datetime import datetime


class EmailWriter:
    """Handles email composition for various land surveying scenarios."""
    
    def __init__(self):
        self.templates = {
            'inquiry': 'inquiry about land survey services',
            'proposal': 'land survey proposal',
            'report': 'survey report delivery',
            'followup': 'project follow-up'
        }
    
    def write_email(self, email_type='inquiry', recipient='', subject='', details=''):
        """Generate a professional email based on type and details."""
        if email_type not in self.templates:
            email_type = 'inquiry'
        
        email_content = f"""To: {recipient if recipient else '[Recipient Email]'}
Subject: {subject if subject else self.templates[email_type].title()}
Date: {datetime.now().strftime('%Y-%m-%d')}

Dear {recipient.split('@')[0].title() if recipient else 'Sir/Madam'},

"""
        
        if email_type == 'inquiry':
            email_content += f"""I am writing to inquire about land surveying services for an upcoming project.

{details if details else 'We are interested in obtaining a professional land survey for [property description]. We would appreciate information about your services, availability, and pricing.'}

Please let me know your availability for an initial consultation.

Best regards,
[Your Name]
[Your Company]
[Contact Information]"""
        
        elif email_type == 'proposal':
            email_content += f"""I am pleased to submit our proposal for land surveying services.

{details if details else 'Based on our initial consultation, we propose to conduct a comprehensive land survey including boundary determination, topographic mapping, and preparation of a detailed survey report.'}

Project Scope:
- Site inspection and analysis
- Boundary survey and marking
- Topographic measurements
- Preparation of survey drawings
- Final report and documentation

We look forward to working with you on this project.

Best regards,
[Your Name]
[Licensed Land Surveyor]
[License Number]"""
        
        elif email_type == 'report':
            email_content += f"""Please find attached the completed land survey report for your property.

{details if details else 'The survey has been completed according to professional standards and includes all boundary markers, measurements, and findings. All documentation is included in the attached report.'}

If you have any questions or require clarification on any aspect of the survey, please do not hesitate to contact me.

Best regards,
[Your Name]
[Licensed Land Surveyor]"""
        
        elif email_type == 'followup':
            email_content += f"""I am following up on the land survey project we discussed.

{details if details else 'I wanted to check if you have had a chance to review the survey documents we provided. Please let me know if you need any additional information or have any questions.'}

I look forward to hearing from you.

Best regards,
[Your Name]"""
        
        return email_content


class ContractWriter:
    """Handles contract generation for land surveying services."""
    
    def generate_contract(self, client_name='', project_address='', 
                         scope='', fee='', date=''):
        """Generate a land surveying service contract."""
        contract_date = date if date else datetime.now().strftime('%Y-%m-%d')
        
        contract = f"""LAND SURVEYING SERVICES AGREEMENT

This Agreement is made on {contract_date}

BETWEEN:
[Surveyor/Company Name], a licensed land surveyor ("Surveyor")
AND:
{client_name if client_name else '[Client Name]'} ("Client")

PROJECT LOCATION:
{project_address if project_address else '[Property Address]'}

1. SCOPE OF SERVICES

The Surveyor agrees to provide the following land surveying services:

{scope if scope else '''- Boundary survey of the property
- Location of existing improvements and structures
- Establishment and marking of property corners
- Preparation of survey plat/drawing
- Research of property records and deeds
- Topographic survey if required
- Final survey report and certification'''}

2. FEES AND PAYMENT

The Client agrees to pay the Surveyor a total fee of {fee if fee else '$[Amount]'} for the services described above.

Payment terms:
- 50% deposit upon signing this agreement
- 50% balance upon completion and delivery of final survey report

3. TIMELINE

The Surveyor will complete the survey work within a reasonable timeframe, weather and site access permitting. Estimated completion: [Duration] from start date.

4. RESPONSIBILITIES

Client Responsibilities:
- Provide site access and notify adjoining property owners
- Provide available property records and documents
- Secure any required permits

Surveyor Responsibilities:
- Perform survey work according to professional standards
- Provide accurate measurements and documentation
- Deliver final survey plat and report

5. PROFESSIONAL STANDARDS

All survey work will be performed in accordance with state surveying standards and regulations by a licensed professional land surveyor.

6. LIMITATIONS

This survey does not include:
- Title examination or title insurance
- Determination of legal property rights or disputes
- Environmental assessments
- Structural engineering assessments

7. LIABILITY

The Surveyor maintains professional liability insurance. Liability is limited to the fee paid for services.

8. ACCEPTANCE

Both parties agree to the terms and conditions outlined in this agreement.

SURVEYOR:                          CLIENT:

_____________________              _____________________
Signature                          Signature

_____________________              _____________________
Name                               Name

_____________________              _____________________
Date                               Date

License Number: [Surveyor License Number]
"""
        return contract


class SurveyDrafter:
    """Handles drafting of survey documents and reports."""
    
    def draft_survey_report(self, property_address='', owner='', 
                           legal_description='', findings=''):
        """Generate a professional survey report draft."""
        report_date = datetime.now().strftime('%Y-%m-%d')
        
        report = f"""LAND SURVEY REPORT

Report Date: {report_date}
Survey Type: Boundary Survey

PROPERTY INFORMATION:
Address: {property_address if property_address else '[Property Address]'}
Owner: {owner if owner else '[Property Owner Name]'}
Legal Description: {legal_description if legal_description else '[Legal Description - Lot, Block, Subdivision]'}

SURVEYOR INFORMATION:
Surveyor: [Licensed Surveyor Name]
License Number: [License Number]
Company: [Company Name]
Contact: [Phone/Email]

PURPOSE OF SURVEY:
This survey was conducted to establish and document the boundaries of the subject property in accordance with professional surveying standards.

METHODS AND PROCEDURES:
1. Research and Review
   - County records examination
   - Deed research and analysis
   - Review of previous surveys
   - Title document review

2. Field Work
   - Physical inspection of property
   - Location of existing monuments and markers
   - Measurement of boundary lines
   - Documentation of improvements and encroachments
   - GPS/Total station measurements

3. Calculations and Analysis
   - Coordinate calculations
   - Closure analysis
   - Boundary line determination
   - Area calculations

FINDINGS AND OBSERVATIONS:

{findings if findings else '''Property Boundaries:
- North boundary: [Length] feet, bearing [Direction]
- East boundary: [Length] feet, bearing [Direction]
- South boundary: [Length] feet, bearing [Direction]
- West boundary: [Length] feet, bearing [Direction]

Total Area: [Acres/Square Feet]

Monuments Found:
- [Description of found monuments and markers]

Monuments Set:
- [Description of new monuments placed]

Improvements Noted:
- [Buildings, fences, driveways, etc.]

Encroachments:
- [Any encroachments noted, if applicable]

Easements:
- [Any easements affecting the property]'''}

CERTIFICATIONS:
I hereby certify that this survey was made under my direct supervision, that I am a duly Licensed Land Surveyor under the laws of [State], and that this survey has been prepared in accordance with the [State] Standards for Land Surveying.

The corners of the subject property have been marked with [monument type] as shown on the accompanying plat.

_________________________________
[Surveyor Name]
Licensed Land Surveyor
License No. [Number]
Date: {report_date}

ATTACHMENTS:
- Survey Plat Drawing
- Field Notes
- Research Documentation
- Photographs (if applicable)

NOTES:
This survey is based on the best available evidence and research. It is subject to any restrictions, easements, or encumbrances that may not be visible or of public record. This survey does not constitute a title opinion or legal determination of property rights.
"""
        return report
    
    def draft_survey_proposal(self, client='', property_address='', 
                             property_size='', services=''):
        """Generate a survey proposal document."""
        proposal_date = datetime.now().strftime('%Y-%m-%d')
        
        proposal = f"""LAND SURVEY PROPOSAL

Date: {proposal_date}

TO: {client if client else '[Client Name]'}
    [Client Address]
    [Client Phone/Email]

RE: Land Survey Services for:
    {property_address if property_address else '[Property Address]'}
    {property_size if property_size else '[Property Size - Acres/Lot Size]'}

Dear {client if client else '[Client Name]'},

Thank you for the opportunity to provide this proposal for land surveying services. We are pleased to offer our professional services for the above-referenced property.

SERVICES PROPOSED:

{services if services else '''We propose to provide the following land surveying services:

1. Boundary Survey
   - Research of property records, deeds, and prior surveys
   - Field location of existing monuments and property corners
   - Measurement and documentation of property boundaries
   - Setting of permanent boundary monuments at property corners
   - Verification of property dimensions and area

2. Topographic Survey (if required)
   - Collection of ground elevation data
   - Location of existing improvements and features
   - Documentation of drainage patterns

3. Survey Plat Preparation
   - Preparation of professional survey plat/drawing
   - Showing all boundaries, monuments, improvements, and easements
   - Bearing and distance information for all property lines
   - Digital CAD file and printed copies

4. Final Documentation
   - Written survey report
   - Professional certification
   - Delivery of all survey documents'''}

DELIVERABLES:
- Certified Survey Plat (3 copies + digital file)
- Written Survey Report
- Field notes and documentation
- Professional Land Surveyor certification

TIMELINE:
Estimated completion: [Duration] from authorization to proceed
(Weather permitting and subject to site access)

FEES:
Total Professional Fee: $[Amount]

Payment Schedule:
- 50% ($[Amount]) due upon authorization
- 50% ($[Amount]) due upon completion

TERMS AND CONDITIONS:
- All work performed by or under the direct supervision of a Licensed Professional Land Surveyor
- Survey completed in accordance with [State] Standards for Land Surveying
- Client to provide site access and available property documents
- Additional services outside this scope will be billed separately

This proposal is valid for 30 days from the date above.

We look forward to working with you on this project. Please contact us if you have any questions or require additional information.

Sincerely,

_____________________
[Surveyor Name]
Licensed Land Surveyor
License No. [Number]
[Company Name]
[Phone]
[Email]

ACCEPTANCE:

I accept this proposal and authorize [Company Name] to proceed with the land surveying services as described above.

Client Signature: _____________________     Date: _____________

Client Name (Print): _____________________
"""
        return proposal


def print_menu():
    """Display the main menu."""
    print("\n" + "="*60)
    print("  DIGITAL OFFICE ASSISTANT - LAND SURVEYING")
    print("="*60)
    print("\nWhat would you like to create today?\n")
    print("1. Write an Email")
    print("2. Generate a Contract")
    print("3. Draft a Survey Document")
    print("4. Exit")
    print("\n" + "="*60)


def email_menu():
    """Handle email writing workflow."""
    print("\n--- EMAIL WRITER ---\n")
    print("Email Types:")
    print("1. Inquiry Email")
    print("2. Proposal Email")
    print("3. Report Delivery Email")
    print("4. Follow-up Email")
    
    choice = input("\nSelect email type (1-4): ").strip()
    type_map = {'1': 'inquiry', '2': 'proposal', '3': 'report', '4': 'followup'}
    email_type = type_map.get(choice, 'inquiry')
    
    recipient = input("Recipient email (press Enter to skip): ").strip()
    subject = input("Subject (press Enter for default): ").strip()
    details = input("Additional details (press Enter for template): ").strip()
    
    writer = EmailWriter()
    email = writer.write_email(email_type, recipient, subject, details)
    
    print("\n" + "="*60)
    print("GENERATED EMAIL:")
    print("="*60)
    print(email)
    print("="*60)
    
    save = input("\nSave to file? (y/n): ").strip().lower()
    if save == 'y':
        filename = input("Enter filename (e.g., email.txt): ").strip()
        if not filename:
            filename = f"email_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w') as f:
            f.write(email)
        print(f"Email saved to {filename}")


def contract_menu():
    """Handle contract generation workflow."""
    print("\n--- CONTRACT GENERATOR ---\n")
    
    client_name = input("Client name (press Enter to skip): ").strip()
    project_address = input("Project address (press Enter to skip): ").strip()
    fee = input("Fee amount (e.g., $5000) (press Enter to skip): ").strip()
    
    print("\nEnter scope of services (press Enter when done, or skip for default):")
    scope_lines = []
    while True:
        line = input()
        if not line:
            break
        scope_lines.append(line)
    scope = '\n'.join(scope_lines) if scope_lines else ''
    
    writer = ContractWriter()
    contract = writer.generate_contract(client_name, project_address, scope, fee)
    
    print("\n" + "="*60)
    print("GENERATED CONTRACT:")
    print("="*60)
    print(contract)
    print("="*60)
    
    save = input("\nSave to file? (y/n): ").strip().lower()
    if save == 'y':
        filename = input("Enter filename (e.g., contract.txt): ").strip()
        if not filename:
            filename = f"contract_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w') as f:
            f.write(contract)
        print(f"Contract saved to {filename}")


def survey_menu():
    """Handle survey document drafting workflow."""
    print("\n--- SURVEY DRAFTER ---\n")
    print("Document Types:")
    print("1. Survey Report")
    print("2. Survey Proposal")
    
    choice = input("\nSelect document type (1-2): ").strip()
    
    if choice == '1':
        property_address = input("Property address (press Enter to skip): ").strip()
        owner = input("Property owner (press Enter to skip): ").strip()
        legal_desc = input("Legal description (press Enter to skip): ").strip()
        
        print("\nEnter findings (press Enter when done, or skip for template):")
        findings_lines = []
        while True:
            line = input()
            if not line:
                break
            findings_lines.append(line)
        findings = '\n'.join(findings_lines) if findings_lines else ''
        
        drafter = SurveyDrafter()
        report = drafter.draft_survey_report(property_address, owner, 
                                            legal_desc, findings)
        
        print("\n" + "="*60)
        print("GENERATED SURVEY REPORT:")
        print("="*60)
        print(report)
        print("="*60)
        
        save = input("\nSave to file? (y/n): ").strip().lower()
        if save == 'y':
            filename = input("Enter filename (e.g., survey_report.txt): ").strip()
            if not filename:
                filename = f"survey_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w') as f:
                f.write(report)
            print(f"Report saved to {filename}")
    
    elif choice == '2':
        client = input("Client name (press Enter to skip): ").strip()
        property_address = input("Property address (press Enter to skip): ").strip()
        property_size = input("Property size (press Enter to skip): ").strip()
        
        print("\nEnter services to be provided (press Enter when done, or skip for default):")
        services_lines = []
        while True:
            line = input()
            if not line:
                break
            services_lines.append(line)
        services = '\n'.join(services_lines) if services_lines else ''
        
        drafter = SurveyDrafter()
        proposal = drafter.draft_survey_proposal(client, property_address, 
                                                property_size, services)
        
        print("\n" + "="*60)
        print("GENERATED SURVEY PROPOSAL:")
        print("="*60)
        print(proposal)
        print("="*60)
        
        save = input("\nSave to file? (y/n): ").strip().lower()
        if save == 'y':
            filename = input("Enter filename (e.g., proposal.txt): ").strip()
            if not filename:
                filename = f"proposal_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w') as f:
                f.write(proposal)
            print(f"Proposal saved to {filename}")


def main():
    """Main application entry point."""
    print("\nWelcome to the Digital Office Assistant!")
    print("Your helper for land surveying documentation")
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            email_menu()
        elif choice == '2':
            contract_menu()
        elif choice == '3':
            survey_menu()
        elif choice == '4':
            print("\nThank you for using Digital Office Assistant!")
            print("Goodbye!\n")
            break
        else:
            print("\nInvalid choice. Please select 1-4.")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user. Goodbye!")
        sys.exit(0)
