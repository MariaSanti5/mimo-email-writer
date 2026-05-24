"""
Demo script for mimo-email-writer.
Usage: MIMO_API_KEY=your-key python demo.py
"""
import asyncio
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from core.engine import EmailWriterEngine


async def main():
    engine = EmailWriterEngine()
    print("📧 AI Email Writer Demo\n")

    result = await engine.generate_email(
        context="Thank a client for renewing their annual contract and discuss expansion plans for Q3",
        tone="professional",
        recipient="Sarah Johnson, VP of Operations",
    )

    print("📧 Subject:", result.get("subject", "N/A"))
    print("\n📝 Email:\n", result.get("email", "N/A"))
    print("\n🔄 Follow-up:\n", result.get("followup", "N/A"))
    print("\n📝 Subject Variants:")
    for v in result.get("subject_variants", []):
        print(f"  • {v}")


if __name__ == "__main__":
    asyncio.run(main())
