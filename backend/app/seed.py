from sqlalchemy.orm import Session
from .models import DeviceCategory, Device, Course, Lesson, Question, TechnologyModel, ModelComponent

def seed(db: Session):
    if db.query(Device).first(): return
    computer = DeviceCategory(slug="computers", name="Computers")
    mobile = DeviceCategory(slug="mobile", name="Mobile")
    db.add_all([computer, mobile]); db.flush()
    db.add_all([
      Device(slug="laptop",name="Laptop",category=computer,description="Portable computer with a battery, display and internal components.",components=["CPU","RAM","SSD","battery","motherboard"],reuse_guidance="Back up and securely erase data before transfer.",repair_guidance="Use qualified repair for internal faults and battery replacement.",recycling_guidance="Use a service that explicitly accepts electronics.",safety_notes="Do not open a swollen battery.",source_url="https://www.ifixit.com/"),
      Device(slug="smartphone",name="Smartphone",category=mobile,description="Handheld computer containing a lithium-ion battery and personal data.",components=["battery","processor","display","camera"],reuse_guidance="Sign out and erase using the manufacturer process.",repair_guidance="Seek professional support for battery or screen damage.",recycling_guidance="Use electronics or manufacturer take-back routes.",safety_notes="Damaged batteries need special handling.",source_url="https://www.ifixit.com/"),
      Device(slug="battery",name="Loose battery",category=mobile,description="Portable energy storage requiring dedicated end-of-life handling.",components=["cells","protective circuit"],reuse_guidance="Only continue use when undamaged and approved for the device.",repair_guidance="Do not repair or open cells.",recycling_guidance="Use authorized battery collection.",safety_notes="Keep damaged cells away from flammable materials.",source_url="https://www.epa.gov/recycle/used-household-batteries")])
    course=Course(slug="computer-fundamentals",title="Computer fundamentals",description="Understand the parts that work together in a computer.")
    lesson=Lesson(slug="cpu-ram-storage",title="CPU, RAM and storage",summary="Three roles, one working system.",objectives=["Identify the role of CPU, RAM and storage"],content="The CPU follows program instructions. RAM holds information currently in use. Persistent storage keeps files when power is removed.",sources=["https://www.britannica.com/technology/computer"],course=course)
    lesson.questions.append(Question(prompt="Which component normally keeps files without power?",options=["RAM","Storage","CPU"],correct_index=1,explanation="Persistent storage keeps files when a device is off."))
    model=TechnologyModel(slug="generic-laptop",name="Generic laptop",description="Original conceptual educational component model.",asset_url=None,source="ReduCycle original conceptual asset",license="CC BY 4.0")
    model.components=[ModelComponent(slug="cpu",name="CPU",description="Central processing unit.",function="Carries out program instructions."),ModelComponent(slug="ram",name="RAM",description="Temporary working memory.",function="Holds active data for quick access."),ModelComponent(slug="ssd",name="SSD",description="Persistent storage.",function="Keeps files when power is off."),ModelComponent(slug="battery",name="Battery",description="Portable energy store.",function="Supplies power away from mains.")]
    db.add_all([course, model]); db.commit()
