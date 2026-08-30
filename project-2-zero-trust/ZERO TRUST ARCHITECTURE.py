#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zero Trust Architecture Implementation Framework
With policy engine, micro-segmentation, and threat simulation
"""

import time
import random
from datetime import datetime
from dataclasses import dataclass, field
from typing import Dict, List, Optional
from enum import Enum
import sys

class TrustLevel(Enum):
    UNTRUSTED = 0
    BASIC = 1
    VERIFIED = 2
    TRUSTED = 3
    COMPROMISED = -1

class AccessLevel(Enum):
    PUBLIC = 0
    INTERNAL = 1
    CONFIDENTIAL = 2
    RESTRICTED = 3
    CRITICAL = 4

@dataclass
class User:
    id: str
    name: str
    email: str
    department: str
    role: str
    clearance_level: AccessLevel
    trust_score: int = 100
    trust_level: TrustLevel = TrustLevel.BASIC
    device_id: str = ""
    location: str = ""
    mfa_enabled: bool = True
    
    def verify_mfa(self) -> bool:
        factors = 0
        if self.device_id:
            factors += 1
        if self.mfa_enabled and random.random() > 0.1:
            factors += 1
        return factors >= 1

@dataclass
class Resource:
    id: str
    name: str
    resource_type: str
    classification: AccessLevel
    data_sensitivity: int
    segmentation_group: str
    requires_mfa: bool = True
    allowed_roles: List[str] = field(default_factory=list)

class PolicyEngine:
    def __init__(self):
        self.access_logs = []
        
    def evaluate_access(self, user: User, resource: Resource, context: Dict) -> Dict:
        risk_score = self.calculate_risk(user, resource, context)
        decision = self.apply_policies(user, resource, context, risk_score)
        
        self.access_logs.append({
            'user': user.id,
            'resource': resource.id,
            'timestamp': time.time(),
            'decision': decision.get('decision'),
            'risk_score': risk_score
        })
        
        return decision
    
    def calculate_risk(self, user: User, resource: Resource, context: Dict) -> int:
        risk = 0
        
        # User trust
        risk += (100 - user.trust_score) * 0.25
        
        # Resource sensitivity
        risk += resource.data_sensitivity * 2
        
        # Location check
        if context.get('location') and context['location'] != user.location:
            risk += 15
            
        # Time check
        hour = datetime.now().hour
        if hour < 6 or hour > 22:
            risk += 10
            
        # Device check
        if context.get('device_id') and context['device_id'] != user.device_id:
            risk += 15
            
        return min(risk, 100)
    
    def apply_policies(self, user: User, resource: Resource, context: Dict, risk_score: int) -> Dict:
        decision = {
            'decision': 'DENY',
            'reason': 'Default deny',
            'risk_factors': []
        }
        
        # Classification check
        if user.clearance_level.value < resource.classification.value:
            decision['reason'] = f'Insufficient clearance: {user.clearance_level} < {resource.classification}'
            return decision
            
        # Role check
        if resource.allowed_roles and user.role not in resource.allowed_roles:
            decision['reason'] = f'Role {user.role} not authorized'
            return decision
            
        # Trust check
        if user.trust_level == TrustLevel.COMPROMISED:
            decision['reason'] = 'User compromised'
            return decision
            
        # MFA check
        if resource.requires_mfa and not user.verify_mfa():
            decision['reason'] = 'MFA required'
            return decision
            
        # Risk threshold
        if risk_score > 70:
            decision['reason'] = f'Risk score too high: {risk_score}'
            return decision
            
        # All checks passed
        decision['decision'] = 'ALLOW'
        decision['reason'] = 'All policies satisfied'
        decision['confidence'] = 100 - risk_score
        
        return decision

class ZeroTrustNetwork:
    def __init__(self, name: str = "ZeroTrust"):
        self.name = name
        self.users: Dict[str, User] = {}
        self.resources: Dict[str, Resource] = {}
        self.segments: Dict[str, List[Resource]] = {}
        self.policy_engine = PolicyEngine()
        self.security_events = []
        
    def add_user(self, user: User):
        self.users[user.id] = user
        
    def add_resource(self, resource: Resource):
        self.resources[resource.id] = resource
        if resource.segmentation_group not in self.segments:
            self.segments[resource.segmentation_group] = []
        self.segments[resource.segmentation_group].append(resource)
        
    def request_access(self, user_id: str, resource_id: str, context: Dict) -> Dict:
        user = self.users.get(user_id)
        resource = self.resources.get(resource_id)
        
        if not user or not resource:
            return {'decision': 'DENY', 'reason': 'User or resource not found'}
            
        decision = self.policy_engine.evaluate_access(user, resource, context)
        
        event = {
            'timestamp': time.time(),
            'user': user.name,
            'resource': resource.name,
            'decision': decision.get('decision'),
            'reason': decision.get('reason')
        }
        self.security_events.append(event)
        
        status = "ALLOWED" if decision.get('decision') == 'ALLOW' else "DENIED"
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {status}: {user.name} -> {resource.name} ({decision.get('reason')})")
        
        return decision
    
    def generate_report(self) -> str:
        report = []
        report.append("=" * 60)
        report.append(f"ZERO TRUST NETWORK REPORT - {self.name}")
        report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("=" * 60)
        report.append("")
        report.append("NETWORK STATISTICS")
        report.append("-" * 40)
        report.append(f"Total Users: {len(self.users)}")
        report.append(f"Total Resources: {len(self.resources)}")
        report.append(f"Network Segments: {len(self.segments)}")
        report.append(f"Security Events: {len(self.security_events)}")
        report.append("")
        report.append("SEGMENT BREAKDOWN")
        report.append("-" * 40)
        for seg, resources in self.segments.items():
            report.append(f"|-- {seg}: {len(resources)} resources")
            for r in resources:
                report.append(f"    |-- {r.name} (Level: {r.classification.value})")
        report.append("")
        report.append("RECENT EVENTS")
        report.append("-" * 40)
        for event in self.security_events[-5:]:
            report.append(f"[{datetime.fromtimestamp(event['timestamp']).strftime('%H:%M:%S')}] {event['user']} -> {event['resource']}: {event['decision']}")
        report.append("")
        report.append("=" * 60)
        
        return "\n".join(report)

def simulate_zero_trust():
    """Run Zero Trust simulation"""
    print("\n" + "=" * 60)
    print("  ZERO TRUST ARCHITECTURE SIMULATION")
    print("=" * 60 + "\n")
    
    # Create network
    network = ZeroTrustNetwork("CorporateZeroTrust")
    
    # Add users
    users = [
        User("U001", "Alice Johnson", "alice@company.com", "Executive", "CEO", AccessLevel.CRITICAL, 
             device_id="D001", location="Office", trust_score=95),
        User("U002", "Bob Smith", "bob@company.com", "IT", "Admin", AccessLevel.RESTRICTED,
             device_id="D002", location="Office", trust_score=90),
        User("U003", "Carol Lee", "carol@company.com", "Finance", "Manager", AccessLevel.CONFIDENTIAL,
             device_id="D003", location="Remote", trust_score=85),
        User("U004", "Dave Wilson", "dave@company.com", "Engineering", "Developer", AccessLevel.INTERNAL,
             device_id="D004", location="Office", trust_score=70)
    ]
    for u in users:
        network.add_user(u)
    
    # Add resources
    resources = [
        Resource("R001", "Core Financial Database", "Database", AccessLevel.CRITICAL, 9, "Critical", 
                 requires_mfa=True, allowed_roles=["CEO", "Manager"]),
        Resource("R002", "Employee Records System", "Application", AccessLevel.RESTRICTED, 8, "HR",
                 requires_mfa=True, allowed_roles=["CEO", "HR Manager"]),
        Resource("R003", "Customer CRM System", "Application", AccessLevel.CONFIDENTIAL, 7, "Sales",
                 requires_mfa=True, allowed_roles=["Sales", "Manager"]),
        Resource("R004", "Internal Wiki", "WebApp", AccessLevel.INTERNAL, 3, "Internal",
                 requires_mfa=False, allowed_roles=["Employee", "Developer"])
    ]
    for r in resources:
        network.add_resource(r)
    
    # Simulate access requests
    print("Simulating access requests...\n")
    
    scenarios = [
        ("U001", "R001", {"location": "Office", "device_id": "D001"}),
        ("U003", "R001", {"location": "Remote", "device_id": "D003"}),
        ("U002", "R004", {"location": "Office", "device_id": "D002"}),
        ("U003", "R002", {"location": "Remote", "device_id": "D003"}),
        ("U001", "R003", {"location": "Office", "device_id": "D001"}),
        ("U004", "R002", {"location": "Office", "device_id": "D004"}),  # Should fail - role mismatch
        ("U002", "R001", {"location": "Office", "device_id": "D002"})   # Should fail - clearance mismatch
    ]
    
    for user_id, resource_id, context in scenarios:
        network.request_access(user_id, resource_id, context)
        time.sleep(0.5)
    
    # Generate report
    report = network.generate_report()
    print("\n" + report)
    
    # Save report
    with open('zero_trust_report.txt', 'w', encoding='utf-8') as f:
        f.write(report)
    print("\nReport saved to 'zero_trust_report.txt'")
    
    return network

if __name__ == "__main__":
    simulate_zero_trust()
