export interface Indicator {
  id: number;
  type: string;
  name: string;
  description: string;
  value: string;
  dump_linked_dump_name: string;
}

export interface TaskData {
  task_name: string;
  status: string;
  task_args: string;
}

export interface Case {
  id: number;
  name: string;
  description: string;
  bucket_id: string;
  last_update: string;
}

export interface Evidence {
  id: number;
  name: string;
  etag: string;
  os: string;
  linked_case: number;
  linked_case_name?: string;  
  linked_case_details?: Case;
  status: number;
  url: string | null;
  source: string | null;
}

export interface YaraRuleSet {
  id: number;
  name: string; 
  description: string;
  rules: YaraRule[];
  status?: number;
}

export interface YaraRule {
  id: number;
  name: string;
  rule_content: string;
  description?: string;
  linked_yararuleset: YaraRuleSet | null;  
  status?: number;
  is_active?: boolean;
  etag?: string;
  source?: string;
  url?: string | null;
}

export interface ProcessInfo {
  PID: number;
  PPID: number;
  ImageFileName: string | null;
  OffsetV: number | null;
  Threads: number | null;
  Handles: number | null;
  SessionId: number | null;
  Wow64: boolean | null;
  CreateTime: string | null;
  ExitTime: string | null;
  __children: ProcessInfo[];
  anomalies: string[] | undefined;
}

export interface LinuxProcessInfo {
  PID: number;
  PPID: number;
  TID: number;
  COMM: string;
  __children: LinuxProcessInfo[];
}

export interface NetworkInfo {
  __children: string[];
  Offset: number;
  Proto: string;
  LocalAddr: string;
  LocalPort: number;
  ForeignAddr: string;
  ForeignPort: number;
  State: string;
  PID: number;
  Owner: string;
  Created: string;
  id: number;
}

interface KnownEnrichedData {
  pslist: ProcessInfo;
  "volatility3.plugins.windows.cmdline.CmdLine"?: { Args: string }[];
  "volatility3.plugins.windows.sessions.Sessions"?: {
    "Session ID": number;
    Process: string;
    "User Name": string;
    "Create Time": string;
  }[];
  "volatility3.plugins.windows.netscan.NetScan"?: NetworkInfo[];
  "volatility3.plugins.windows.netstat.NetStat"?: NetworkInfo[];
}

export interface EnrichedProcessData extends KnownEnrichedData {
  [key: string]: ProcessInfo | NetworkInfo | unknown;
}

export interface Plugin {
  name: string;
  icon: string;
  description: string;
  display: string;
  category: string;
  results: boolean;
}

export interface Artefact {
  [key: string]: unknown;
  __childrens?: Artefact[];
}

export interface Connection {
  __children: Connection[];
  Offset: number;
  Proto: string;
  LocalAddr: string;
  LocalPort: number;
  ForeignAddr: string;
  ForeignPort: number;
  State: string;
  PID: number;
  Owner: string;
  Created: string;
  id: number;
}

// Define the structure of a graph node
interface GraphNode {
  id: string;
  label: string;
  x: number;
  y: number;
  size: number;
}

// Define the structure of a graph edge
interface GraphEdge {
  id: string;
  source: string;
  target: string;
  label: string;
}

export interface GraphData {
  nodes: GraphNode[];
  edges: GraphEdge[];
}

export interface Symbol {
  id: number;
  name: string;
  os: string;
  description: number;
}