import { useEffect, useMemo, useState } from "react";
import {
  Card, Metric, Text, Title, BarChart, DonutChart, AreaChart,
  Badge, Flex, Grid, TabGroup, TabList, Tab, TabPanels, TabPanel
} from "@tremor/react";
import { Activity, Bell, Clock3, Users, RefreshCw, Github } from "lucide-react";

const API = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

const demo = {
  project: "CogniStream",
  report_type: "Developer Flow Analytics",
  data_note: "Synthetic demonstration data. Event-free time is not a direct measure of cognitive flow.",
  overall_kpis: {
    total_developers: 2,
    total_coding_minutes: 150,
    total_slack_events: 3,
    total_automated_alerts: 1,
    average_longest_event_free_minutes: 42.5,
    average_long_interval_percentage: 50
  },
  developer_metrics: [
    {developer_id:"DEV001",session_duration_minutes:60,total_slack_events:2,automated_alerts:1,longest_event_free_minutes:25,average_event_free_minutes:20,long_interval_percentage:0,slack_events_per_hour:2,automated_alerts_per_hour:1},
    {developer_id:"DEV002",session_duration_minutes:90,total_slack_events:1,automated_alerts:0,longest_event_free_minutes:60,average_event_free_minutes:45,long_interval_percentage:66.67,slack_events_per_hour:0.67,automated_alerts_per_hour:0}
  ]
};

function KpiCard({ title, value, subtitle, icon: Icon }) {
  return <Card className="kpi-card">
    <Flex justifyContent="between" alignItems="center">
      <Text>{title}</Text><Icon size={18} className="muted-icon" />
    </Flex>
    <Metric>{value}</Metric>
    <Text className="kpi-subtitle">{subtitle}</Text>
  </Card>;
}

export default function App() {
  const [data, setData] = useState(demo);
  const [loading, setLoading] = useState(true);
  const [apiState, setApiState] = useState("Connecting");

  async function loadData() {
    setLoading(true);
    try {
      const response = await fetch(`${API}/api/v1/dashboard`);
      if (!response.ok) throw new Error(`API returned ${response.status}`);
      const payload = await response.json();
      setData(payload);
      setApiState("Live API");
    } catch (error) {
      setData(demo);
      setApiState("Demo data");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => { loadData(); }, []);

  const overview = data.overall_kpis || demo.overall_kpis;
  const developers = data.developer_metrics || [];
  const durationData = useMemo(() => developers.map(d => ({
    developer: d.developer_id,
    "Coding minutes": d.session_duration_minutes,
    "Event-free minutes (longest)": d.longest_event_free_minutes
  })), [developers]);
  const activityData = useMemo(() => developers.map(d => ({
    developer: d.developer_id,
    "Slack events": d.total_slack_events,
    "Automated alerts": d.automated_alerts
  })), [developers]);
  const flowData = useMemo(() => developers.map(d => ({
    developer: d.developer_id,
    "Long interval share": d.long_interval_percentage
  })), [developers]);

  return <main className="shell">
    <header className="topbar">
      <div className="brand"><div className="brand-mark"><Activity size={22}/></div><div><div className="brand-name">CogniStream</div><div className="brand-caption">DEVELOPER FLOW ANALYTICS</div></div></div>
      <div className="top-actions">
        <Badge color={apiState === "Live API" ? "emerald" : "amber"}>{apiState}</Badge>
        <button className="refresh" onClick={loadData} aria-label="Refresh dashboard"><RefreshCw size={16}/><span>Refresh</span></button>
      </div>
    </header>

    <section className="intro">
      <div><div className="eyebrow">ENGINEERING INTELLIGENCE / OVERVIEW</div><h1>Developer flow overview</h1><p>Understand recorded coding activity, communication events and event-free intervals.</p></div>
      <div className="updated">{loading ? "Refreshing data…" : "Dashboard data loaded"}</div>
    </section>

    <Grid numItems={1} numItemsSm={2} numItemsLg={4} className="gap-4">
      <KpiCard title="Developers observed" value={overview.total_developers ?? 0} subtitle="Unique developer records" icon={Users}/>
      <KpiCard title="Coding time" value={`${overview.total_coding_minutes ?? 0} min`} subtitle="Recorded IDE session duration" icon={Clock3}/>
      <KpiCard title="Slack events" value={overview.total_slack_events ?? 0} subtitle="Messages and notifications" icon={Activity}/>
      <KpiCard title="Automated alerts" value={overview.total_automated_alerts ?? 0} subtitle="Recorded alert events" icon={Bell}/>
    </Grid>

    <section className="section-heading"><div><div className="eyebrow">ACTIVITY BREAKDOWN</div><h2>Team signals</h2></div><span className="section-note">Based on available event records</span></section>
    <Grid numItems={1} numItemsLg={2} className="gap-4">
      <Card className="chart-card"><Title>Coding time and longest event-free interval</Title><Text>Minutes by developer</Text><BarChart className="chart" data={durationData} index="developer" categories={["Coding minutes","Event-free minutes (longest)"]} colors={["blue","cyan"]} yAxisWidth={45} showLegend={true}/></Card>
      <Card className="chart-card"><Title>Communication events</Title><Text>Slack activity observed during recorded sessions</Text><BarChart className="chart" data={activityData} index="developer" categories={["Slack events","Automated alerts"]} colors={["violet","amber"]} yAxisWidth={35} showLegend={true}/></Card>
    </Grid>

    <section className="section-heading"><div><div className="eyebrow">DEVELOPER DETAILS</div><h2>Individual activity</h2></div></section>
    <Card className="table-card">
      <TabGroup>
        <TabList><Tab>Developer metrics</Tab><Tab>Event-free intervals</Tab></TabList>
        <TabPanels>
          <TabPanel>
            <div className="table-wrap"><table><thead><tr><th>Developer</th><th>Session</th><th>Slack events</th><th>Alerts</th><th>Events / hour</th></tr></thead>
              <tbody>{developers.map(d=><tr key={d.developer_id}><td><strong>{d.developer_id}</strong></td><td>{d.session_duration_minutes} min</td><td>{d.total_slack_events}</td><td>{d.automated_alerts}</td><td>{d.slack_events_per_hour ?? "—"}</td></tr>)}</tbody>
            </table></div>
          </TabPanel>
          <TabPanel>
            <div className="table-wrap"><table><thead><tr><th>Developer</th><th>Longest interval</th><th>Average interval</th><th>Long interval share</th></tr></thead>
              <tbody>{developers.map(d=><tr key={d.developer_id}><td><strong>{d.developer_id}</strong></td><td>{d.longest_event_free_minutes} min</td><td>{d.average_event_free_minutes} min</td><td>{d.long_interval_percentage}%</td></tr>)}</tbody>
            </table></div>
          </TabPanel>
        </TabPanels>
      </TabGroup>
    </Card>

    <Card className="note-card"><div className="note-icon"><Activity size={18}/></div><div><strong>Interpretation note</strong><p>{data.data_note || demo.data_note} These indicators describe recorded activity; they do not diagnose cognitive load or prove that a notification interrupted a developer.</p></div></Card>
    <footer><span>COGNISTREAM · ANALYTICS PROTOTYPE</span><span>Python · Polars · FastAPI · React · Tremor</span></footer>
  </main>;
}
