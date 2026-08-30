#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Phishing Awareness Simulation Framework
Educational tool for cybersecurity awareness training with ethical simulation
"""

import random
import json
from datetime import datetime
from dataclasses import dataclass, field
from typing import Dict, List, Optional
import sys

@dataclass
class Participant:
    id: str
    name: str
    email: str
    department: str
    training_completed: bool = False
    previous_click_count: int = 0
    
@dataclass
class PhishingAttempt:
    id: str
    subject: str
    sender: str
    template_type: str
    content: str
    delivered: bool = False
    clicked: bool = False
    reported: bool = False
    credentials_entered: bool = False
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())

class PhishingSimulation:
    def __init__(self, campaign_name: str):
        self.campaign_name = campaign_name
        self.participants: List[Participant] = []
        self.phishing_emails: List[PhishingAttempt] = []
        self.results = {
            'delivered': 0,
            'clicked': 0,
            'reported': 0,
            'credentials_entered': 0
        }
        
    def add_participant(self, participant: Participant):
        self.participants.append(participant)
        
    def add_phishing_email(self, email: PhishingAttempt):
        self.phishing_emails.append(email)
        
    def simulate_campaign(self):
        """Simulate sending phishing emails to participants"""
        print("\n" + "=" * 60)
        print(f"  PHISHING SIMULATION: {self.campaign_name}")
        print("=" * 60 + "\n")
        
        for participant in self.participants:
            for email in self.phishing_emails:
                # Simulate delivery (90% success rate)
                if random.random() < 0.9:
                    email.delivered = True
                    self.results['delivered'] += 1
                    
                    # Simulate click (based on participant history)
                    click_probability = 0.3 - (participant.previous_click_count * 0.05)
                    click_probability = max(0.05, click_probability)
                    
                    if random.random() < click_probability:
                        email.clicked = True
                        self.results['clicked'] += 1
                        participant.previous_click_count += 1
                        
                        # Simulate credentials entered (50% chance after click)
                        if random.random() < 0.5:
                            email.credentials_entered = True
                            self.results['credentials_entered'] += 1
                    else:
                        # Simulate reporting (10% chance if not clicked)
                        if random.random() < 0.1:
                            email.reported = True
                            self.results['reported'] += 1
        
        return self.results
    
    def generate_report(self) -> str:
        """Generate comprehensive simulation report"""
        total = len(self.participants) * len(self.phishing_emails)
        
        report = []
        report.append("=" * 60)
        report.append(f"PHISHING AWARENESS SIMULATION REPORT")
        report.append(f"Campaign: {self.campaign_name}")
        report.append(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("=" * 60)
        report.append("")
        report.append("PARTICIPANT STATISTICS")
        report.append("-" * 40)
        report.append(f"Total Participants: {len(self.participants)}")
        report.append("")
        report.append("DEPARTMENT BREAKDOWN")
        for dept in set(p.department for p in self.participants):
            count = sum(1 for p in self.participants if p.department == dept)
            report.append(f"|-- {dept}: {count}")
        
        report.append("")
        report.append("SIMULATION RESULTS")
        report.append("-" * 40)
        report.append(f"Emails Delivered: {self.results['delivered']}")
        report.append(f"Emails Clicked: {self.results['clicked']}")
        report.append(f"Emails Reported: {self.results['reported']}")
        report.append(f"Credentials Entered: {self.results['credentials_entered']}")
        
        # Calculate percentages
        if self.results['delivered'] > 0:
            click_rate = (self.results['clicked'] / self.results['delivered']) * 100
            report.append(f"Click Rate: {click_rate:.1f}%")
        
        report.append("")
        report.append("THREAT ANALYSIS")
        report.append("-" * 40)
        
        if self.results['clicked'] > 0:
            credential_rate = (self.results['credentials_entered'] / self.results['clicked']) * 100
            report.append(f"Credential Harvest Rate: {credential_rate:.1f}%")
        
        report.append("")
        report.append("RECOMMENDATIONS")
        report.append("-" * 40)
        
        if self.results['clicked'] > 0:
            report.append("Based on simulation results:")
            report.append("  * Implement MFA on all accounts immediately")
            report.append("  * Schedule mandatory security awareness training")
            report.append("  * Conduct monthly phishing simulations")
            report.append("  * Deploy email filtering solutions")
        else:
            report.append("  * Maintain current security awareness program")
            report.append("  * Continue regular training and simulations")
        
        report.append("")
        report.append("=" * 60)
        
        return "\n".join(report)
    
    def generate_dashboard_html(self) -> str:
        """Generate interactive HTML dashboard"""
        total = len(self.participants) * len(self.phishing_emails)
        click_rate = (self.results['clicked'] / self.results['delivered'] * 100) if self.results['delivered'] > 0 else 0
        
        html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Phishing Simulation Dashboard</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1a1a2e, #16213e, #0f3460);
            color: #fff;
            padding: 20px;
            min-height: 100vh;
        }}
        .container {{ max-width: 1200px; margin: 0 auto; }}
        .header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px;
            background: rgba(255,255,255,0.1);
            border-radius: 20px;
            margin-bottom: 30px;
            border: 1px solid rgba(255,255,255,0.1);
        }}
        .title {{
            font-size: 2.5em;
            font-weight: 700;
            background: linear-gradient(45deg, #e94560, #ff6b6b);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }}
        .card {{
            background: rgba(255,255,255,0.05);
            padding: 20px;
            border-radius: 15px;
            border: 1px solid rgba(255,255,255,0.1);
            backdrop-filter: blur(5px);
            transition: transform 0.3s;
        }}
        .card:hover {{ transform: translateY(-5px); }}
        .card-header {{
            font-size: 1.2em;
            margin-bottom: 15px;
            color: #e94560;
            font-weight: 600;
        }}
        .stat-number {{
            font-size: 2.5em;
            font-weight: bold;
            background: linear-gradient(45deg, #e94560, #ff6b6b);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        .stat-grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 15px;
            margin: 20px 0;
        }}
        .stat-item {{
            text-align: center;
            padding: 15px;
            background: rgba(255,255,255,0.05);
            border-radius: 10px;
        }}
        .stat-label {{
            color: rgba(255,255,255,0.7);
            margin-top: 5px;
        }}
        .progress-bar {{
            height: 20px;
            background: rgba(255,255,255,0.1);
            border-radius: 10px;
            margin-top: 10px;
            overflow: hidden;
        }}
        .progress-fill {{
            height: 100%;
            border-radius: 10px;
            transition: width 1s ease;
        }}
        .progress-danger {{ background: linear-gradient(90deg, #e94560, #ff6b6b); }}
        .progress-warning {{ background: linear-gradient(90deg, #f9ca24, #f0932b); }}
        .progress-success {{ background: linear-gradient(90deg, #6ab04c, #badc58); }}
        .participant-list {{
            max-height: 300px;
            overflow-y: auto;
        }}
        .participant-item {{
            display: flex;
            justify-content: space-between;
            padding: 8px 10px;
            border-bottom: 1px solid rgba(255,255,255,0.05);
        }}
        @media (max-width: 768px) {{
            .stat-grid {{ grid-template-columns: repeat(2, 1fr); }}
            .grid {{ grid-template-columns: 1fr; }}
            .title {{ font-size: 1.8em; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div>
                <span class="title">Phishing Simulation Dashboard</span>
                <p style="color: rgba(255,255,255,0.7);">{self.campaign_name}</p>
            </div>
            <div>
                <span style="padding: 10px 20px; background: rgba(233,69,96,0.2); border-radius: 20px; border: 1px solid #e94560;">
                    Security Awareness
                </span>
            </div>
        </div>
        
        <div class="stat-grid">
            <div class="stat-item">
                <div class="stat-number">{len(self.participants)}</div>
                <div class="stat-label">Participants</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{self.results['delivered']}</div>
                <div class="stat-label">Emails Delivered</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{self.results['clicked']}</div>
                <div class="stat-label">Emails Clicked</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">{self.results['credentials_entered']}</div>
                <div class="stat-label">Credentials Exposed</div>
            </div>
        </div>
        
        <div class="grid">
            <div class="card">
                <div class="card-header">Key Metrics</div>
                <div style="margin: 10px 0;">
                    <div style="display: flex; justify-content: space-between;">
                        <span>Click Rate</span>
                        <span>{click_rate:.1f}%</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress-fill progress-danger" style="width: {click_rate:.0f}%;"></div>
                    </div>
                </div>
                <div style="margin: 10px 0;">
                    <div style="display: flex; justify-content: space-between;">
                        <span>Report Rate</span>
                        <span>{(self.results['reported'] / self.results['delivered'] * 100) if self.results['delivered'] > 0 else 0:.1f}%</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress-fill progress-success" style="width: {(self.results['reported'] / self.results['delivered'] * 100) if self.results['delivered'] > 0 else 0:.0f}%;"></div>
                    </div>
                </div>
                <div style="margin: 10px 0;">
                    <div style="display: flex; justify-content: space-between;">
                        <span>Credential Harvest Rate</span>
                        <span>{(self.results['credentials_entered'] / self.results['clicked'] * 100) if self.results['clicked'] > 0 else 0:.1f}%</span>
                    </div>
                    <div class="progress-bar">
                        <div class="progress-fill progress-warning" style="width: {(self.results['credentials_entered'] / self.results['clicked'] * 100) if self.results['clicked'] > 0 else 0:.0f}%;"></div>
                    </div>
                </div>
            </div>
            
            <div class="card">
                <div class="card-header">Participants</div>
                <div class="participant-list">
'''
        for p in self.participants:
            html += f'''
                    <div class="participant-item">
                        <span>{p.name}</span>
                        <span style="font-size:0.8em; color: rgba(255,255,255,0.5);">{p.department}</span>
                    </div>
'''
        html += '''
                </div>
            </div>
            
            <div class="card">
                <div class="card-header">Phishing Emails</div>
'''
        for email in self.phishing_emails:
            status = "Delivered" if email.delivered else "Pending"
            if email.clicked:
                status = "Clicked"
            if email.credentials_entered:
                status = "Compromised"
            if email.reported:
                status = "Reported"
            
            html += f'''
                <div style="padding: 10px; border-bottom: 1px solid rgba(255,255,255,0.05);">
                    <div><strong>{email.subject}</strong></div>
                    <div style="font-size:0.8em; color: rgba(255,255,255,0.5);">From: {email.sender}</div>
                    <div style="font-size:0.8em; color: rgba(255,255,255,0.5);">Status: {status}</div>
                </div>
'''
        html += '''
            </div>
        </div>
    </div>
</body>
</html>
'''
        return html

def run_phishing_simulation():
    """Run the phishing awareness simulation"""
    print("\n" + "=" * 60)
    print("  PHISHING AWARENESS SIMULATION")
    print("  Educational Security Training Tool")
    print("=" * 60 + "\n")
    
    # Create simulation
    sim = PhishingSimulation("Q4 2026 Security Awareness")
    
    # Add participants
    participants = [
        Participant("P001", "Alice Johnson", "alice@company.com", "Executive"),
        Participant("P002", "Bob Smith", "bob@company.com", "IT"),
        Participant("P003", "Carol Lee", "carol@company.com", "Finance"),
        Participant("P004", "Dave Wilson", "dave@company.com", "Engineering"),
        Participant("P005", "Eva Martinez", "eva@company.com", "Marketing"),
        Participant("P006", "Frank Chen", "frank@company.com", "HR"),
        Participant("P007", "Grace Kim", "grace@company.com", "Sales"),
        Participant("P008", "Henry Park", "henry@company.com", "Operations")
    ]
    
    for p in participants:
        sim.add_participant(p)
    
    # Add phishing emails
    phishing_emails = [
        PhishingAttempt(
            id="E001",
            subject="Important: Your password will expire in 24 hours",
            sender="security@company-security.com",
            template_type="Password Reset",
            content="Please click the link below to verify your account and reset your password..."
        ),
        PhishingAttempt(
            id="E002",
            subject="Urgent: Payroll Update Required",
            sender="hr@company-verification.net",
            template_type="Payroll",
            content="We need you to verify your bank account details for the upcoming payroll..."
        ),
        PhishingAttempt(
            id="E003",
            subject="Meeting Rescheduled - Please Confirm",
            sender="calendar@company-meetings.com",
            template_type="Meeting",
            content="Please click to confirm your attendance for the rescheduled meeting..."
        )
    ]
    
    for e in phishing_emails:
        sim.add_phishing_email(e)
    
    # Run simulation
    results = sim.simulate_campaign()
    
    # Generate report
    report = sim.generate_report()
    print(report)
    
    # Generate dashboard
    dashboard = sim.generate_dashboard_html()
    
    # Save files
    with open('phishing_simulation_report.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    print("\nReport saved to 'phishing_simulation_report.txt'")
    
    with open('phishing_dashboard.html', 'w', encoding='utf-8') as f:
        f.write(dashboard)
    print("Dashboard saved to 'phishing_dashboard.html'")
    
    return sim

if __name__ == "__main__":
    run_phishing_simulation()
