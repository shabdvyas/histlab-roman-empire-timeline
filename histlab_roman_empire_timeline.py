"""Roman Empire Timeline Explorer."""
from dataclasses import dataclass

@dataclass
class Event:
    year:int  # negative = BC
    title:str
    period:str
    description:str
    def label(self):
        era="BC" if self.year<0 else "AD"
        return f"{abs(self.year)} {era} - {self.title}"

EVENTS=[
 Event(-753,"Founding of Rome","Kingdom","Romulus traditionally founds Rome on the Palatine Hill."),
 Event(-509,"Roman Republic established","Republic","Last king expelled; consuls elected annually."),
 Event(-264,"First Punic War begins","Republic","Rome fights Carthage over Sicily."),
 Event(-146,"Destruction of Carthage","Republic","Third Punic War ends; Rome dominates Mediterranean."),
 Event(-44,"Assassination of Julius Caesar","Republic","Caesar killed on the Ides of March."),
 Event(-27,"Augustus becomes first emperor","Empire","Octavian takes title Augustus; Pax Romana begins."),
 Event(64,"Great Fire of Rome","Empire","Fire devastates Rome under Nero."),
 Event(79,"Eruption of Mount Vesuvius","Empire","Pompeii and Herculaneum buried."),
 Event(117,"Empire at greatest extent","Empire","Trajan's conquests peak at about 5 million sq km."),
 Event(212,"Edict of Caracalla","Empire","Citizenship granted to all free men in empire."),
 Event(330,"Constantinople founded","Late Antiquity","Constantine moves capital east."),
 Event(395,"Empire split East-West","Late Antiquity","Theodosius divides empire between sons."),
 Event(476,"Fall of Western Roman Empire","Late Antiquity","Romulus Augustulus deposed by Odoacer."),
 Event(1453,"Fall of Constantinople","Late Antiquity","Ottomans capture Constantinople, ending Byzantine Empire."),
]

def by_period(period):
    return [e for e in EVENTS if e.period.lower()==period.lower()]

def between(start,end):
    return [e for e in sorted(EVENTS,key=lambda x:x.year) if start<=e.year<=end]

def search(keyword):
    k=keyword.lower()
    return [e for e in EVENTS if k in e.title.lower() or k in e.description.lower()]

def gaps():
    s=sorted(EVENTS,key=lambda x:x.year)
    return [(s[i+1].year-s[i].year,s[i].title,s[i+1].title) for i in range(len(s)-1)]

def longest_gap():
    return max(gaps())

def total_span():
    years=[e.year for e in EVENTS]
    return max(years)-min(years)

def period_counts():
    counts={}
    for e in EVENTS: counts[e.period]=counts.get(e.period,0)+1
    return counts

def nearest_event(year):
    return min(EVENTS,key=lambda e:abs(e.year-year))

def main():
    print("="*60); print("ROMAN EMPIRE TIMELINE"); print("="*60)
    for e in sorted(EVENTS,key=lambda x:x.year):
        print(f"  {e.label():55} [{e.period}]")
    print(f"\nTotal span covered: {total_span()} years ({len(EVENTS)} events)")
    print("\nEvents per period:")
    for p,c in period_counts().items(): print(f"  {p}: {c}")
    print("\nEmpire period events:")
    for e in by_period("Empire"): print(" ",e.label(),"-",e.description)
    g=longest_gap()
    print(f"\nLongest gap: {g[0]} years between '{g[1]}' and '{g[2]}'")
    print("\nSearch 'fire':",[e.title for e in search("fire")])
    print("Nearest event to AD 100:",nearest_event(100).label())
    print("\nEvents 1 AD to 400 AD:",len(between(1,400)))

if __name__=="__main__":
    main()

def events_by_century():
    """Group events by century number (negative for BC)."""
    groups={}
    for e in EVENTS:
        century=(abs(e.year)-1)//100+1
        if e.year<0: century=-century
        groups.setdefault(century,[]).append(e.title)
    return groups

def timeline_summary():
    """Print a compact century-by-century summary."""
    print("\n--- Century Summary ---")
    for century in sorted(events_by_century()):
        label=f"{abs(century)}th c. BC" if century<0 else f"{century}th c. AD"
        print(f"  {label}: {len(events_by_century()[century])} event(s)")
    republic=by_period("Republic"); empire=by_period("Empire")
    if republic and empire:
        print(f"  Republic events: {len(republic)}, Empire events: {len(empire)}")
    print(f"  First event: {min(EVENTS,key=lambda e:e.year).label()}")
    print(f"  Last event: {max(EVENTS,key=lambda e:e.year).label()}")

if __name__=="__main__":
    timeline_summary()
