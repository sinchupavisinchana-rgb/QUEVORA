
import { useState } from "react";
import "./App.css";

const initialQueue = [
  { token: "Q001", name: "Aarav Sharma", service: "General Consultation", wait: "Now", status: "Serving" },
  { token: "Q002", name: "Priya Reddy", service: "General Consultation", wait: "5 min", status: "Waiting" },
  { token: "Q003", name: "Rahul Kumar", service: "Health Checkup", wait: "10 min", status: "Waiting" },
  { token: "Q004", name: "Sneha Patel", service: "General Consultation", wait: "15 min", status: "Waiting" },
  { token: "Q005", name: "Arjun Mehta", service: "Health Checkup", wait: "20 min", status: "Waiting" },
];

function App() {
  const [activePage, setActivePage] = useState("Overview");
  const [queue, setQueue] = useState(initialQueue);
  const [search, setSearch] = useState("");

  const navigation = [
    { name: "Overview", icon: "◫" },
    { name: "Live Queue", icon: "☷" },
    { name: "Customers", icon: "♙" },
    { name: "Analytics", icon: "▥" },
    { name: "Settings", icon: "⚙" },
  ];

  const filteredQueue = queue.filter((person) =>
    `${person.name} ${person.token}`.toLowerCase().includes(search.toLowerCase())
  );

  function callNext() {
    setQueue((current) => {
      const nextIndex = current.findIndex((person) => person.status === "Waiting");
      if (nextIndex === -1) return current;

      return current.map((person, index) => {
        if (person.status === "Serving") {
          return { ...person, status: "Completed", wait: "Done" };
        }
        if (index === nextIndex) {
          return { ...person, status: "Serving", wait: "Now" };
        }
        return person;
      });
    });
  }

  const waitingCount = queue.filter((person) => person.status === "Waiting").length;
  const servingCount = queue.filter((person) => person.status === "Serving").length;
  const completedCount = queue.filter((person) => person.status === "Completed").length;

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">Q</div>
          <div>
            <h2>QUEVORA</h2>
            <span>QUEUE INTELLIGENCE</span>
          </div>
        </div>

        <div className="workspace-label">WORKSPACE</div>

        <nav className="navigation">
          {navigation.map((item) => (
            <button
              key={item.name}
              className={`nav-item ${activePage === item.name ? "active" : ""}`}
              onClick={() => setActivePage(item.name)}
            >
              <span className="nav-icon">{item.icon}</span>
              {item.name}
              {item.name === "Live Queue" && <span className="nav-count">{waitingCount}</span>}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="upgrade-card">
            <div className="upgrade-icon">✦</div>
            <h3>Elevate your service</h3>
            <p>Discover smarter ways to manage your customers.</p>
            <button onClick={() => setActivePage("Analytics")}>Explore insights ↗</button>
          </div>

          <div className="profile">
            <div className="avatar">Q</div>
            <div className="profile-info">
              <strong>QUEVORA Admin</strong>
              <span>Business Manager</span>
            </div>
            <span className="profile-menu">•••</span>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div className="breadcrumb">
            Workspace <span>/</span> <strong>{activePage}</strong>
          </div>
          <div className="topbar-right">
            <div className="system-status">
              <span className="online-dot"></span>
              System overview
            </div>
            <button className="notification-button">♧<i></i></button>
            <div className="top-avatar">QA</div>
          </div>
        </header>

        <section className="dashboard-content">
          <div className="welcome-row">
            <div>
              <div className="eyebrow">FRIDAY, NOVEMBER 27, 2026</div>
              <h1>{activePage === "Overview" ? "Good morning, Admin" : activePage}</h1>
              <p className="welcome-subtitle">
                Here's what's happening with your queue today.
              </p>
            </div>
            <div className="header-actions">
              <button className="secondary-button" onClick={() => window.location.reload()}>
                ↻ Refresh
              </button>
              <button className="primary-button" onClick={() => setActivePage("Live Queue")}>
                + Manage queue
              </button>
            </div>
          </div>

          <div className="business-banner">
            <div className="banner-symbol">✦</div>
            <div className="banner-text">
              <span>YOUR BUSINESS WORKSPACE</span>
              <h3>QUEVORA Healthcare Center</h3>
              <p>Bengaluru, Karnataka · Healthcare services</p>
            </div>
            <div className="banner-open">
              <span className="online-dot"></span> Operating
            </div>
          </div>

          <div className="section-heading">
            <div>
              <h2>Performance overview</h2>
              <p>Monitor your queue activity at a glance.</p>
            </div>
            <span className="today-label">Today <span>⌄</span></span>
          </div>

          <div className="stats-grid">
            <div className="stat-card">
              <div className="stat-top">
                <span>Total customers</span>
                <span className="stat-icon purple">♙</span>
              </div>
              <h2>{queue.length + completedCount}</h2>
              <div className="stat-bottom"><span className="positive">↗ 12.8%</span> vs yesterday</div>
              <div className="stat-line purple-line"></div>
            </div>

            <div className="stat-card">
              <div className="stat-top">
                <span>Currently waiting</span>
                <span className="stat-icon orange">◷</span>
              </div>
              <h2>{waitingCount}</h2>
              <div className="stat-bottom"><span className="neutral">Live count</span> in the queue</div>
              <div className="stat-line orange-line"></div>
            </div>

            <div className="stat-card">
              <div className="stat-top">
                <span>Currently serving</span>
                <span className="stat-icon blue">◉</span>
              </div>
              <h2>{servingCount}</h2>
              <div className="stat-bottom"><span className="positive">● Active</span> service counter</div>
              <div className="stat-line blue-line"></div>
            </div>

            <div className="stat-card">
              <div className="stat-top">
                <span>Completed today</span>
                <span className="stat-icon green">✓</span>
              </div>
              <h2>{completedCount}</h2>
              <div className="stat-bottom"><span className="positive">● Updated</span> this session</div>
              <div className="stat-line green-line"></div>
            </div>
          </div>

          <div className="content-grid">
            <section className="panel queue-panel">
              <div className="panel-header">
                <div>
                  <div className="panel-title-row">
                    <h2>Live queue</h2>
                    <span className="live-badge"><span></span> LIVE</span>
                  </div>
                  <p>Track and manage customer tokens.</p>
                </div>
                <button className="text-button" onClick={() => setActivePage("Live Queue")}>View all ↗</button>
              </div>

              <div className="queue-toolbar">
                <div className="search-box">
                  <span>⌕</span>
                  <input
                    value={search}
                    onChange={(event) => setSearch(event.target.value)}
                    placeholder="Search customer or token..."
                  />
                </div>
                <button className="filter-button">☷ Filter</button>
              </div>

              <div className="table-wrap">
                <table>
                  <thead>
                    <tr>
                      <th>TOKEN</th>
                      <th>CUSTOMER</th>
                      <th>SERVICE</th>
                      <th>WAIT TIME</th>
                      <th>STATUS</th>
                    </tr>
                  </thead>
                  <tbody>
                    {filteredQueue.map((person) => (
                      <tr key={person.token}>
                        <td><span className="token">{person.token}</span></td>
                        <td><strong className="customer-name">{person.name}</strong></td>
                        <td>{person.service}</td>
                        <td>{person.wait}</td>
                        <td>
                          <span className={`status ${person.status.toLowerCase()}`}>
                            {person.status}
                          </span>
                        </td>
                      </tr>
                    ))}
                    {filteredQueue.length === 0 && (
                      <tr><td colSpan="5" className="empty-state">No matching customers found.</td></tr>
                    )}
                  </tbody>
                </table>
              </div>

              <div className="queue-footer">
                <span>Showing {filteredQueue.length} customers</span>
                <button onClick={callNext} className="call-next-button">Call next customer →</button>
              </div>
            </section>

            <section className="panel insights-panel">
              <div className="panel-header">
                <div>
                  <h2>Queue insights</h2>
                  <p>Today's service snapshot.</p>
                </div>
                <span className="insight-menu">•••</span>
              </div>

              <div className="wait-insight">
                <div className="insight-label">AVERAGE WAIT TIME</div>
                <div className="wait-value">15 <span>min</span></div>
                <span className="insight-caption">Estimated service duration</span>
              </div>

              <div className="insight-divider"></div>

              <div className="insight-metric">
                <div className="metric-icon purple">◷</div>
                <div><strong>10 min</strong><span>Average service time</span></div>
              </div>
              <div className="insight-metric">
                <div className="metric-icon green">↗</div>
                <div><strong>92%</strong><span>Service efficiency</span></div>
              </div>
              <div className="insight-metric">
                <div className="metric-icon orange">♙</div>
                <div><strong>{queue.length}</strong><span>Today's sample entries</span></div>
              </div>

              <button className="insights-link" onClick={() => setActivePage("Analytics")}>
                View detailed analytics →
              </button>
            </section>
          </div>

          <footer className="dashboard-footer">
            <span>© 2026 QUEVORA. Smart queues. Better experiences.</span>
            <span><span className="online-dot"></span> Dashboard interface preview</span>
          </footer>
        </section>
      </main>
    </div>
  );
}

export default App;
