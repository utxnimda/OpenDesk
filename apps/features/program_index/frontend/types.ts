export const sourceLabels: Record<string, string> = {
  'start-menu': '开始菜单',
  desktop: '桌面',
  'registered-app': 'Windows 应用',
  'app-path': 'App Paths',
  directory: '扫描目录',
};

export interface IndexState {
  roots: string[];
  fixedDrives: string[];
  count: number;
  updatedAt: string | null;
  warnings: string[];
  scan: {
    status: 'idle' | 'running' | 'cancelling' | 'cancelled' | 'completed' | 'failed';
    stage: string;
    found: number;
    error: string | null;
  };
}

export interface Program {
  id: string;
  name: string;
  target: string;
  sources: string[];
  category: string;
  manual: boolean;
}

export interface QueryResult {
  items: Program[];
  total: number;
  categories: { name: string; count: number }[];
}
