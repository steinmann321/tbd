## **Todo App Workflows

### **Lane Configuration**
- **WF-001**: Configure complete lane setup (names, order, count) with fixed sidebars: Filter sidebar (left), Follow-up sidebar (right)
- **WF-002**: Default preconfigured lanes: Fast Lane, Next, Backlog
- **WF-003**: Designate one priority lane as "default follow-up appearance lane" for auto-moved items
- **WF-004**: Each todo assigned to exactly one lane at any time

### **Lane Structure & Display**
- **WF-005**: Each lane displays as accordion with two sections: Open (top) and Done (bottom)
- **WF-006**: Lane header shows total item count for that lane
- **WF-007**: Both Open and Done sections can be visible simultaneously (no auto-toggle)
- **WF-008**: Auto-moved follow-up items appear at top of Open section (above manually assigned items)

### **Todo Card Creation**
- **WF-009**: Click add button in Open section header to create new todo
- **WF-010**: Click free space in lane to create todo: top (above first), between todos, or at end
- **WF-011**: New card creation focuses on title field for in-place editing
- **WF-012**: Title is mandatory field; all other card attributes optional
- **WF-013**: Card displays only available information and resizes accordingly

### **Todo Card Editing**
- **WF-014**: In-place editing allowed for all card attributes
- **WF-015**: Enter key saves current card and creates new card directly below
- **WF-016**: Click elsewhere saves changes and exits edit mode
- **WF-017**: Escape key reverts changes and exits edit mode
- **WF-018**: Complete checkbox visible on all cards in lanes

### **Trash Management**
- **WF-019**: Trash bin located at bottom of filter sidebar
- **WF-020**: Drag todo to trash bin marks todo as deleted
- **WF-021**: Click trash bin filter displays all deleted todos
- **WF-022**: Deleted todos marked as deleted but remain accessible via trash filter
- **WF-023**: Empty trash bin functionality permanently removes all deleted todos
- **WF-024**: Drag todo out of trash bin restores todo to original or default lane

### **Sidebar Management**
- **WF-025**: Toggle project filter sidebar visibility on/off (default: visible)
- **WF-026**: Toggle follow-up sidebar visibility on/off (default: visible)
- **WF-027**: Sidebar toggle states persist across sessions

### **Search & Filtering**
- **WF-028**: "Search" filter performs fulltext wildcard OR search across all todos (excluding deleted)
- **WF-029**: "All" filter (position 2) displays all todos regardless of project (excluding deleted)
- **WF-030**: "Unassigned" filter shows todos without project assignment (excluding deleted)
- **WF-031**: All filters display resulting todos in their respective assigned lanes
- **WF-032**: Trash filter shows deleted todos in dedicated trash view

### **Calendar Integration**
- **WF-033**: Calendar displays one past week + today + future dates
- **WF-034**: Today marked distinctly, past dates grayed out
- **WF-035**: Colored dots indicate follow-up date density (future dates only, excluding deleted)
- **WF-036**: Todos droppable only on future calendar dates (not today/past)

### **Priority Management** 
- **WF-037**: Drag todo between user-configured lanes for lane assignment
- **WF-038**: Auto-escalation: Follow-up items with date=today move to designated appearance lane automatically
- **WF-039**: Auto-moved follow-up items display pink exclamation mark as "New/Unread" indicator
- **WF-040**: Pink exclamation mark disappears on user interaction (click, drag, edit, or manual acknowledgment)
- **WF-041**: Move todos between Open and Done sections within same lane

### **Project Assignment**
- **WF-042**: Drag todo onto project filter to assign project context
- **WF-043**: Click project filter to display only todos assigned to that project (excluding deleted)
- **WF-044**: Add/remove project filters from sidebar

### **Temporal Scheduling**
- **WF-045**: Drag todo from any lane to future calendar date creates follow-up
- **WF-046**: Todo with future follow-up date automatically resides in Follow-up sidebar
- **WF-047**: Follow-up sidebar sorts by date ascending (earliest first)
- **WF-048**: Due date defaults to follow-up date if no explicit due date set
- **WF-049**: Moving todo out of Follow-up sidebar removes follow-up date

### **Daily Operations**
- **WF-050**: System auto-moves follow-up items from Follow-up sidebar to configured appearance lane when date=today
- **WF-051**: User triages between custom lanes based on daily priorities
- **WF-052**: Cross-lane dragging for lane reassignment throughout day
- **WF-053**: New/Unread indicator behaves like familiar notification systems (Outlook, Teams)

### **Multi-dimensional Organization**
- **WF-054**: Todo assignment logic: Future date → Follow-up sidebar; No date → User lanes; Deleted → Trash
- **WF-055**: Project filters work independently of lane assignment system
- **WF-056**: Visual drag-and-drop for all assignment operations (project, lane, scheduling, trash)
- **WF-057**: Lane sorting: Auto-moved follow-ups (top of Open) → Manually assigned items (below in Open) → Done items (bottom section)