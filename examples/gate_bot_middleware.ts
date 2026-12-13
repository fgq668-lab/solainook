// 3-Line SolNook Pre-Trade Anti-Rug Gate for TypeScript / Node / Bun Solana Bots.
// Free tier: 20 calls/day. Unlock full 44k+/day Parquet + turnkey Anti-Rug Bot ($2 / ~0.015 SOL Trial): https://sol.ainook.app/datasets?utm_source=github#pricing

export interface SolNookGate {
  mint: string;
  risk_score: number;
  verdict: "PASS" | "WARN" | "BLOCK";
  block0: {bundle_share_pct: number};
  dev_history: {dump_60s_rate_pct: number};
  tweet_forensics: {status: string};
}

export async function passSolNookGate(mint: string, apiKey = process.env.SOLNOOK_API_KEY || ""): Promise<boolean> {
  const headers: Record<string, string> = apiKey ? { "X-API-Key": apiKey } : {};
  const res = await fetch(`https://sol.ainook.app/api/v1/gate/${encodeURIComponent(mint)}`, { headers });
  if (res.status === 402) throw new Error("SolNook free quota reached. Try $2 (~0.015 SOL) 24h Trial at https://sol.ainook.app/datasets?utm_source=github#pricing");
  if (!res.ok) return false;
  const g = (await res.json()) as SolNookGate;
  return ["PASS","WARN"].includes(g.verdict) && Number.isFinite(g.risk_score) && g.risk_score <= 35
    && Number.isFinite(g.block0?.bundle_share_pct) && g.block0.bundle_share_pct <= 25
    && Number.isFinite(g.dev_history?.dump_60s_rate_pct) && g.dev_history.dump_60s_rate_pct <= 40
    && ["FRESH","VIP6_LIVE","NONE"].includes(g.tweet_forensics?.status);
}
