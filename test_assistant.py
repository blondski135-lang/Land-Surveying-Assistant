#!/usr/bin/env python3
"""
Tests for the Digital Office Assistant
"""

from office_assistant import EmailWriter, ContractWriter, SurveyDrafter


def test_email_writer():
    """Test email writing functionality."""
    print("Testing EmailWriter...")
    writer = EmailWriter()
    
    # Test all email types
    email_types = ['inquiry', 'proposal', 'report', 'followup']
    for email_type in email_types:
        email = writer.write_email(
            email_type=email_type,
            recipient='test@example.com',
            subject='Test Subject',
            details='Test details'
        )
        assert len(email) > 0, f"Email generation failed for type: {email_type}"
        assert 'To: test@example.com' in email, f"Recipient not in email: {email_type}"
        assert 'Subject:' in email, f"Subject missing in email: {email_type}"
    
    print("✓ EmailWriter tests passed")


def test_contract_writer():
    """Test contract generation functionality."""
    print("Testing ContractWriter...")
    writer = ContractWriter()
    
    # Test contract generation with all parameters
    contract = writer.generate_contract(
        client_name='Test Client',
        project_address='123 Test St',
        scope='Test scope',
        fee='$5000',
        date='2025-01-01'
    )
    assert len(contract) > 0, "Contract generation failed"
    assert 'Test Client' in contract, "Client name not in contract"
    assert '123 Test St' in contract, "Address not in contract"
    assert '$5000' in contract, "Fee not in contract"
    assert 'LAND SURVEYING SERVICES AGREEMENT' in contract, "Contract title missing"
    
    # Test contract generation with defaults
    contract = writer.generate_contract()
    assert len(contract) > 0, "Contract generation with defaults failed"
    assert 'LAND SURVEYING SERVICES AGREEMENT' in contract, "Contract title missing"
    
    print("✓ ContractWriter tests passed")


def test_survey_drafter():
    """Test survey document drafting functionality."""
    print("Testing SurveyDrafter...")
    drafter = SurveyDrafter()
    
    # Test survey report
    report = drafter.draft_survey_report(
        property_address='456 Test Ave',
        owner='Test Owner',
        legal_description='Lot 1, Block 2',
        findings='Test findings'
    )
    assert len(report) > 0, "Survey report generation failed"
    assert '456 Test Ave' in report, "Address not in report"
    assert 'Test Owner' in report, "Owner not in report"
    assert 'LAND SURVEY REPORT' in report, "Report title missing"
    
    # Test survey proposal
    proposal = drafter.draft_survey_proposal(
        client='Test Client',
        property_address='789 Test Rd',
        property_size='5 acres',
        services='Test services'
    )
    assert len(proposal) > 0, "Survey proposal generation failed"
    assert 'Test Client' in proposal, "Client not in proposal"
    assert '789 Test Rd' in proposal, "Address not in proposal"
    assert 'LAND SURVEY PROPOSAL' in proposal, "Proposal title missing"
    
    # Test with defaults
    report = drafter.draft_survey_report()
    assert len(report) > 0, "Survey report with defaults failed"
    
    proposal = drafter.draft_survey_proposal()
    assert len(proposal) > 0, "Survey proposal with defaults failed"
    
    print("✓ SurveyDrafter tests passed")


def main():
    """Run all tests."""
    print("\n" + "="*60)
    print("RUNNING TESTS FOR DIGITAL OFFICE ASSISTANT")
    print("="*60 + "\n")
    
    try:
        test_email_writer()
        test_contract_writer()
        test_survey_drafter()
        
        print("\n" + "="*60)
        print("ALL TESTS PASSED ✓")
        print("="*60 + "\n")
        return 0
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}\n")
        return 1
    except Exception as e:
        print(f"\n✗ ERROR: {e}\n")
        return 1


if __name__ == "__main__":
    exit(main())
