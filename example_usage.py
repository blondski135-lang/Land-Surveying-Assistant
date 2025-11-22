#!/usr/bin/env python3
"""
Example usage of the Digital Office Assistant
Demonstrates all three main features: emails, contracts, and surveys
"""

from office_assistant import EmailWriter, ContractWriter, SurveyDrafter


def example_emails():
    """Demonstrate email writing functionality."""
    print("\n" + "="*70)
    print("EXAMPLE 1: EMAIL WRITING")
    print("="*70)
    
    writer = EmailWriter()
    
    # Example 1: Inquiry email
    print("\n--- Inquiry Email ---")
    email = writer.write_email(
        email_type='inquiry',
        recipient='client@example.com',
        subject='Land Survey Services Inquiry',
        details='I need a boundary survey for a 10-acre residential property.'
    )
    print(email)
    
    # Example 2: Proposal email
    print("\n\n--- Proposal Email ---")
    email = writer.write_email(
        email_type='proposal',
        recipient='potential.client@example.com',
        subject='Survey Proposal for 123 Main Street'
    )
    print(email)


def example_contract():
    """Demonstrate contract generation functionality."""
    print("\n\n" + "="*70)
    print("EXAMPLE 2: CONTRACT GENERATION")
    print("="*70 + "\n")
    
    writer = ContractWriter()
    
    contract = writer.generate_contract(
        client_name='ABC Development Company',
        project_address='500 Business Park Drive, Suite 200',
        scope='''- Complete boundary survey of 25-acre commercial parcel
- Topographic survey with 1-foot contour intervals
- ALTA/NSPS Land Title Survey
- Location of all utilities and improvements
- Preparation of survey plat meeting ALTA standards''',
        fee='$15,000',
        date='2025-11-22'
    )
    print(contract)


def example_survey_documents():
    """Demonstrate survey document drafting functionality."""
    print("\n\n" + "="*70)
    print("EXAMPLE 3: SURVEY DOCUMENT DRAFTING")
    print("="*70)
    
    drafter = SurveyDrafter()
    
    # Example 1: Survey Report
    print("\n--- Survey Report ---")
    report = drafter.draft_survey_report(
        property_address='742 Evergreen Terrace, Springfield',
        owner='Homer J. Simpson',
        legal_description='Lot 23, Block 7, Evergreen Terrace Subdivision, Plat Book 45, Page 12',
        findings='''Property Boundaries:
- North boundary: 150.00 feet, bearing N 89°45'30" E
- East boundary: 200.00 feet, bearing S 00°15'15" E
- South boundary: 150.00 feet, bearing S 89°45'30" W
- West boundary: 200.00 feet, bearing N 00°15'15" W

Total Area: 0.69 acres (30,000 square feet)

Monuments Found:
- 1/2" iron rod at NE corner
- 1/2" iron rod at SE corner
- 1/2" iron rod at SW corner (bent)

Monuments Set:
- 5/8" iron rod with cap at NW corner (replacement)
- 5/8" iron rod with cap at SW corner (replacement)

Improvements Noted:
- Single-family residence (approximately 2,400 sq ft)
- Detached garage (approximately 400 sq ft)
- Chain-link fence along south property line
- Concrete driveway

Encroachments:
- Neighbor's shed encroaches 1.5 feet onto SE corner
- Tree branches overhang from adjacent property on east side

Easements:
- 10-foot utility easement along rear (west) property line
- 5-foot drainage easement along front (east) property line'''
    )
    print(report)
    
    # Example 2: Survey Proposal
    print("\n\n--- Survey Proposal ---")
    proposal = drafter.draft_survey_proposal(
        client='Springfield Development LLC',
        property_address='1000-1050 Industrial Boulevard',
        property_size='15 acres',
        services='''We propose to provide comprehensive land surveying services including:

1. Research and Title Review
   - Complete title search and deed research
   - Review of all recorded plats and surveys
   - Analysis of easements and restrictions

2. Boundary Survey
   - Field location and verification of all property corners
   - Establishment of boundary monuments per state standards
   - Measurement of all property lines
   - Documentation of adjoining properties

3. Topographic Survey
   - Collection of ground elevation data at 50-foot intervals
   - Location of all existing improvements
   - Identification of wetlands and drainage features
   - Vegetation mapping

4. ALTA/NSPS Survey
   - Full ALTA/NSPS Land Title Survey per current standards
   - Table A Optional Items 1, 2, 3, 4, 6, 7(a), 8, 9, 11(a), 13, 16, 17, 19
   - Utility investigation and mapping

5. Deliverables
   - ALTA/NSPS survey plat (5 copies + digital CAD)
   - Boundary survey plat (3 copies + digital)
   - Topographic survey drawing (digital CAD)
   - Written survey report with certifications
   - Digital photographs of site conditions'''
    )
    print(proposal)


def main():
    """Run all examples."""
    print("\n" + "="*70)
    print("DIGITAL OFFICE ASSISTANT - DEMONSTRATION")
    print("="*70)
    print("\nThis script demonstrates the three main features of the assistant:")
    print("1. Email Writing")
    print("2. Contract Generation")
    print("3. Survey Document Drafting")
    
    # Run all examples
    example_emails()
    example_contract()
    example_survey_documents()
    
    print("\n\n" + "="*70)
    print("DEMONSTRATION COMPLETE")
    print("="*70)
    print("\nTo use the interactive assistant, run: python3 office_assistant.py")
    print()


if __name__ == "__main__":
    main()
