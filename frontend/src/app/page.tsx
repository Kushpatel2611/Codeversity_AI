"use client";

import { useState } from "react";
import { ArrowRight, Loader2, CheckCircle, AlertCircle, Copy, Trash2, Edit2, Check, X, RefreshCw, Sparkles, LayoutGrid, Share2, Send } from "lucide-react";
import { generateCampaign, BrandData, CampaignDay } from "@/lib/api";
import { cn } from "@/lib/utils";

interface Post {
  id: string;
  platform: "Twitter" | "LinkedIn" | "Instagram";
  content: string;
  status: "draft" | "approved" | "posted";
  imageUrl?: string;
  videoConfig?: any;
}

const VideoPreview = ({ brandName, color = "blue" }: { brandName: string, color?: string }) => (
  <div className="w-full h-full bg-zinc-950 overflow-hidden relative flex items-center justify-center group-hover:scale-105 transition-transform duration-700">
    <div className={`absolute w-32 h-32 rounded-full border-4 border-${color}-500 opacity-20 animate-[spin_8s_linear_infinite]`}></div>
    <div className={`absolute w-48 h-48 rounded-full border-2 border-${color}-400 opacity-10 animate-[spin_12s_linear_infinite_reverse]`}></div>
    <div className="text-center z-10">
      <h3 className={`text-2xl font-bold text-white tracking-widest uppercase`}>
        {brandName}
      </h3>
      <div className="flex items-center justify-center gap-2 mt-2">
        <div className="w-2 h-2 bg-red-500 rounded-full animate-pulse"></div>
        <p className="text-[10px] text-zinc-400 uppercase tracking-widest">Rec</p>
      </div>
    </div>
    <div className="absolute inset-0 bg-gradient-to-t from-zinc-950 via-transparent to-transparent"></div>
  </div>
);

export default function Home() {
  const [url, setUrl] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [brandData, setBrandData] = useState<BrandData | null>(null);

  // Post State
  const [posts, setPosts] = useState<Post[]>([]);
  const [editingId, setEditingId] = useState<string | null>(null);
  const [editContent, setEditContent] = useState("");
  const [selectedPlatform, setSelectedPlatform] = useState<"All" | "Twitter" | "LinkedIn" | "Instagram">("All");

  const [isPosting, setIsPosting] = useState<string | null>(null); // ID of post currently posting

  const mapCampaignToPosts = (campaign: CampaignDay[]): Post[] => {
    // Distribute campaign days across platforms for demo variety
    const platforms: ("Twitter" | "LinkedIn" | "Instagram")[] = ["LinkedIn", "Twitter", "Instagram", "LinkedIn", "Instagram", "Twitter", "Instagram"];

    return campaign.map((day, index) => ({
      id: Date.now().toString() + "-" + index,
      platform: platforms[index % platforms.length],
      content: `${day.copy.caption}\n\n${day.copy.hashtags.map(t => '#' + t).join(' ')}`,
      status: "draft",
      imageUrl: undefined, // In a real app, we'd fetch the image from the prompt here or in a separate call
      videoConfig: day.video_config
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!url) return;

    setIsLoading(true);
    setError(null);
    try {
      // USE REAL BACKEND ORCHESTRATOR
      const response = await generateCampaign(url);
      setBrandData(response.brand_data);
      const newPosts = mapCampaignToPosts(response.calendar);
      setPosts(newPosts);
    } catch (err: any) {
      setError(err.message || "Something went wrong");
    } finally {
      setIsLoading(false);
    }
  };

  const handleDelete = (id: string) => {
    setPosts(posts.filter(p => p.id !== id));
  };

  const handleClearAll = () => {
    setPosts([]);
  };

  const handleApprove = (id: string) => {
    setPosts(posts.map(p => p.id === id ? { ...p, status: "approved" } : p));
  };

  // NEW: Mock Posting to Social Media
  const handlePost = async (post: Post) => {
    setIsPosting(post.id);

    // Auto-copy content to clipboard for convenience
    try {
      await navigator.clipboard.writeText(post.content);
    } catch (err) {
      console.error("Failed to copy text", err);
    }

    // Open Platform Logic
    let shareUrl = "";
    switch (post.platform) {
      case "Twitter":
        shareUrl = `https://twitter.com/intent/tweet?text=${encodeURIComponent(post.content)}`;
        break;
      case "LinkedIn":
        shareUrl = "https://www.linkedin.com/feed/"; // LinkedIn API requires auth for sharing, opening feed is best fallback
        break;
      case "Instagram":
        shareUrl = "https://www.instagram.com/"; // Instagram web doesn't support direct posting intent
        break;
    }

    if (shareUrl) {
      window.open(shareUrl, "_blank", "noopener,noreferrer");
    }

    // Simulate "posting" success in local UI to give feedback
    await new Promise(resolve => setTimeout(resolve, 1500));

    setPosts(prev => prev.map(p => p.id === post.id ? { ...p, status: "posted" } : p));
    setIsPosting(null);
  };

  const handleStartEdit = (post: Post) => {
    setEditingId(post.id);
    setEditContent(post.content);
  };

  const handleSaveEdit = () => {
    if (editingId) {
      setPosts(posts.map(p => p.id === editingId ? { ...p, content: editContent } : p));
      setEditingId(null);
      setEditContent("");
    }
  };

  const handleCancelEdit = () => {
    setEditingId(null);
    setEditContent("");
  };

  const handleCopy = (content: string) => {
    navigator.clipboard.writeText(content);
  };

  const filteredPosts = selectedPlatform === "All"
    ? posts
    : posts.filter(p => p.platform === selectedPlatform);

  if (brandData) {
    return (
      <div className="flex h-screen bg-zinc-50 font-sans text-zinc-900 overflow-hidden">
        {/* Sidebar: High Contrast, Professional Dark Theme */}
        <aside className="w-80 bg-zinc-900 text-white flex flex-col h-full shadow-2xl z-20 relative flex-shrink-0">
          <div className="p-8 border-b border-zinc-800">
            <h1 className="text-xl font-bold tracking-tight flex items-center gap-2">
              <Sparkles className="w-5 h-5 text-indigo-400" />
              AutoBrand AI
            </h1>
            <p className="text-xs text-zinc-500 mt-2 uppercase tracking-wider">Campaign Manager</p>
          </div>

          <div className="p-6 flex-1 overflow-y-auto">
            <div className="mb-8">
              <div className="w-12 h-12 bg-white rounded-lg flex items-center justify-center text-zinc-900 text-xl font-bold mb-4 shadow-lg">
                {brandData.brand_name.charAt(0)}
              </div>
              <h2 className="text-2xl font-bold mb-1">{brandData.brand_name}</h2>
              <p className="text-sm text-zinc-400">{brandData.primary_color}</p>
            </div>

            <div className="space-y-8">
              <div>
                <h3 className="text-xs font-bold text-zinc-500 uppercase tracking-wider mb-3">Target Audience</h3>
                <div className="bg-zinc-800/50 p-4 rounded-lg border border-zinc-700/50">
                  <p className="text-sm text-zinc-300 leading-relaxed font-medium">{brandData.audience}</p>
                </div>
              </div>

              <div>
                <h3 className="text-xs font-bold text-zinc-500 uppercase tracking-wider mb-3">Products & Services</h3>
                <ul className="space-y-2">
                  {(brandData.products || []).map((offering, i) => (
                    <li key={i} className="text-sm text-zinc-300 flex items-start gap-3 p-2 rounded cursor-default">
                      <div className="w-1.5 h-1.5 rounded-full bg-indigo-500 mt-1.5 shrink-0" />
                      <span>{offering}</span>
                    </li>
                  ))}
                  {(!brandData.products || brandData.products.length === 0) && (
                    <li className="text-sm text-zinc-500 italic">No products detected.</li>
                  )}
                </ul>
              </div>

              <div>
                <h3 className="text-xs font-bold text-zinc-500 uppercase tracking-wider mb-3">Brand DNA</h3>
                <div className="flex flex-wrap gap-2">
                  {(brandData.tone || []).map((t, i) => (
                    <span key={i} className="px-3 py-1 bg-zinc-800/50 text-xs font-medium text-zinc-400 rounded-full cursor-default border border-zinc-800">{t}</span>
                  ))}
                </div>
              </div>
            </div>
          </div>

          <div className="p-6 border-t border-zinc-700 bg-zinc-900 mt-auto">
            <button
              onClick={() => setBrandData(null)}
              className="w-full py-3 bg-zinc-800 border border-zinc-600 rounded-lg text-sm font-bold text-zinc-300 hover:text-white hover:bg-zinc-700 hover:border-zinc-500 transition-all shadow-lg flex items-center justify-center gap-2 active:scale-95"
            >
              <RefreshCw className="w-4 h-4" />
              Analyze New URL
            </button>
          </div>
        </aside>

        {/* Main Content: Card Based layout */}
        <main className="flex-1 overflow-y-auto bg-zinc-100 p-8 lg:p-12 relative">
          {/* Header Area */}
          <header className="max-w-7xl mx-auto mb-10 flex flex-col md:flex-row md:items-end justify-between gap-6">
            <div>
              <h2 className="text-3xl font-bold text-zinc-900 tracking-tight mb-2">Campaign Assets</h2>
              <p className="text-zinc-500">Manage your AI-generated social media content.</p>
            </div>

            <div className="flex items-center gap-3 bg-white p-1 rounded-xl shadow-sm border border-zinc-200">
              {(["All", "Twitter", "LinkedIn", "Instagram"] as const).map((platform) => (
                <button
                  key={platform}
                  onClick={() => setSelectedPlatform(platform)}
                  className={cn(
                    "px-4 py-2 text-sm font-medium rounded-lg transition-all",
                    selectedPlatform === platform
                      ? "bg-zinc-900 text-white shadow-md transform scale-105"
                      : "text-zinc-500 hover:text-zinc-900 hover:bg-zinc-50"
                  )}
                >
                  {platform}
                </button>
              ))}
            </div>
          </header>

          {/* Toolbar */}
          <div className="max-w-7xl mx-auto mb-8 flex justify-end gap-3 rounded-xl">
            <button
              onClick={handleClearAll}
              className="px-5 py-2.5 bg-white text-zinc-700 text-sm font-semibold rounded-lg hover:bg-zinc-50 transition shadow-sm border border-zinc-200 flex items-center gap-2"
            >
              <Trash2 className="w-4 h-4" />
              Clear Workspace
            </button>
          </div>

          {/* Content Grid */}
          <div className="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-3 gap-8">
            {filteredPosts.length === 0 ? (
              <div className="col-span-full h-96 flex flex-col items-center justify-center bg-white rounded-2xl border-2 border-dashed border-zinc-200 text-zinc-400">
                {isLoading ? (
                  <div className="flex flex-col items-center">
                    <Loader2 className="w-10 h-10 animate-spin text-indigo-500 mb-4" />
                    <p className="text-lg font-medium text-zinc-600">Generating Campaign...</p>
                    <p className="text-sm text-zinc-400">Crafting copy, designing visuals, and scheduling.</p>
                  </div>
                ) : (
                  <>
                    <LayoutGrid className="w-12 h-12 mb-4 opacity-20" />
                    <p className="text-lg font-medium">Your workspace is empty</p>
                  </>
                )}
              </div>
            ) : filteredPosts.map((post) => (
              <article
                key={post.id}
                className={cn(
                  "bg-white rounded-2xl shadow-sm border overflow-hidden flex flex-col transition-all duration-300 hover:shadow-xl hover:-translate-y-1 group",
                  post.status === "posted" ? "border-blue-500 ring-1 ring-blue-500" :
                    post.status === "approved" ? "border-green-500 ring-1 ring-green-500 shadow-green-100" : "border-zinc-200"
                )}
              >
                {/* Card Header / Visual */}
                <div className="h-56 bg-zinc-100 relative overflow-hidden group/image">
                  {post.platform === "Instagram" ? (
                    <VideoPreview brandName={brandData?.brand_name || "Brand"} />
                  ) : post.imageUrl ? (
                    <div className="w-full h-full relative group-hover/image:scale-105 transition-transform duration-700">
                      <img src={post.imageUrl} alt="Generated Asset" className="w-full h-full object-cover" />
                      <div className="absolute inset-0 bg-black/10 group-hover/image:bg-transparent transition-colors" />
                    </div>
                  ) : (
                    <div className="w-full h-full flex items-center justify-center bg-zinc-100 text-zinc-400 relative">
                      {/* Placeholder pattern */}
                      <div className="absolute inset-0 opacity-10" style={{ backgroundImage: 'radial-gradient(#cbd5e1 1px, transparent 1px)', backgroundSize: '10px 10px' }}></div>
                      <div className="flex flex-col items-center z-10">
                        <div className="w-12 h-12 bg-white rounded-xl shadow-sm flex items-center justify-center mb-2">
                          <Sparkles className="w-6 h-6 text-indigo-400" />
                        </div>
                        <span className="text-xs font-bold text-zinc-500 uppercase tracking-wider">AI Asset</span>
                      </div>
                    </div>
                  )}

                  {/* Platform Badge */}
                  <div className="absolute top-4 left-4">
                    <span className={cn(
                      "px-3 py-1 text-xs font-bold rounded-full shadow-sm backdrop-blur-md border border-white/20",
                      post.platform === "Twitter" ? "bg-sky-500/90 text-white" :
                        post.platform === "LinkedIn" ? "bg-blue-700/90 text-white" :
                          "bg-pink-600/90 text-white"
                    )}>
                      {post.platform}
                    </span>
                  </div>

                  {/* Status Badge */}
                  <div className="absolute top-4 right-4 flex flex-col items-end gap-2">
                    {post.status === "approved" && (
                      <div className="bg-green-500 text-white px-3 py-1 rounded-full text-xs font-bold shadow-lg flex items-center gap-1.5 animate-in fade-in zoom-in">
                        <Check className="w-3 h-3" strokeWidth={4} /> Approved
                      </div>
                    )}
                    {post.status === "posted" && (
                      <div className="bg-blue-600 text-white px-3 py-1 rounded-full text-xs font-bold shadow-lg flex items-center gap-1.5 animate-in fade-in zoom-in">
                        <Share2 className="w-3 h-3" strokeWidth={3} /> Posted
                      </div>
                    )}
                  </div>
                </div>

                {/* Card Body */}
                <div className="p-6 flex-1 flex flex-col">
                  <div className="flex-1 mb-6">
                    {editingId === post.id ? (
                      <textarea
                        value={editContent}
                        onChange={(e) => setEditContent(e.target.value)}
                        className="w-full h-40 p-4 text-sm bg-zinc-50 border border-indigo-300 rounded-xl focus:ring-2 focus:ring-indigo-100 focus:border-indigo-500 outline-none resize-none font-medium text-zinc-700 shadow-inner"
                        autoFocus
                      />
                    ) : (
                      <p className="text-sm text-zinc-600 leading-relaxed whitespace-pre-wrap font-medium">
                        {post.content}
                      </p>
                    )}
                  </div>

                  {/* Action Bar */}
                  <div className="flex items-center justify-between pt-4 border-t border-zinc-100">
                    <div className="flex gap-1">
                      {post.status === "draft" && editingId !== post.id && (
                        <button onClick={() => handleStartEdit(post)} className="p-2 text-zinc-400 hover:text-indigo-600 hover:bg-indigo-50 rounded-lg transition" title="Edit">
                          <Edit2 className="w-4 h-4" />
                        </button>
                      )}
                      {editingId !== post.id && (
                        <button onClick={() => handleCopy(post.content)} className="p-2 text-zinc-400 hover:text-zinc-700 hover:bg-zinc-100 rounded-lg transition" title="Copy">
                          <Copy className="w-4 h-4" />
                        </button>
                      )}
                      <button onClick={() => handleDelete(post.id)} className="p-2 text-zinc-400 hover:text-red-500 hover:bg-red-50 rounded-lg transition" title="Delete">
                        <Trash2 className="w-4 h-4" />
                      </button>
                    </div>

                    {/* Right Side Actions */}
                    {editingId === post.id ? (
                      <div className="flex gap-2">
                        <button onClick={handleCancelEdit} className="px-3 py-1.5 text-xs font-bold text-zinc-500 hover:bg-zinc-100 rounded-lg transition">Cancel</button>
                        <button onClick={handleSaveEdit} className="px-3 py-1.5 text-xs font-bold bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition">Save</button>
                      </div>
                    ) : post.status === "draft" ? (
                      <button
                        onClick={() => handleApprove(post.id)}
                        className="px-4 py-2 text-xs font-bold text-zinc-900 bg-zinc-100 hover:bg-green-500 hover:text-white rounded-lg transition-all duration-300 flex items-center gap-2 group/btn"
                      >
                        Approve
                        <Check className="w-3 h-3 group-hover/btn:scale-125 transition-transform" />
                      </button>
                    ) : post.status === "approved" ? (
                      <button
                        onClick={() => handlePost(post)}
                        disabled={isPosting === post.id}
                        className="px-4 py-2 text-xs font-bold text-white bg-indigo-600 hover:bg-indigo-700 rounded-lg transition-all duration-300 flex items-center gap-2 shadow-md shadow-indigo-200"
                      >
                        {isPosting === post.id ? (
                          <>
                            <Loader2 className="w-3 h-3 animate-spin" /> Posting...
                          </>
                        ) : (
                          <>
                            Post Now <Send className="w-3 h-3" />
                          </>
                        )}
                      </button>
                    ) : (
                      <span className="text-xs font-bold text-blue-600 flex items-center gap-1">
                        <Share2 className="w-3 h-3" /> Live
                      </span>
                    )}
                  </div>
                </div>
              </article>
            ))}
          </div>
        </main>
      </div>
    );
  }

  // Landing / Setup Screen
  return (
    <div className="min-h-screen bg-zinc-50 flex flex-col justify-center items-center p-6 text-zinc-900 font-sans selection:bg-indigo-100 selection:text-indigo-900">
      <div className="max-w-4xl w-full grid grid-cols-1 md:grid-cols-2 bg-white rounded-3xl shadow-2xl overflow-hidden border border-zinc-100">
        {/* Left Side: Form */}
        <div className="p-10 md:p-14 flex flex-col justify-center relative">
          <div className="absolute top-8 left-8 flex items-center gap-2">
            <div className="w-8 h-8 bg-black rounded-lg flex items-center justify-center">
              <Sparkles className="w-4 h-4 text-white" />
            </div>
            <span className="font-bold tracking-tight text-lg">AutoBrand AI</span>
          </div>

          <div className="mt-12">
            <h1 className="text-4xl font-extrabold text-zinc-900 tracking-tight leading-tight mb-4">
              Scale your brand <span className="text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-violet-600">voice.</span>
            </h1>
            <p className="text-zinc-500 text-lg mb-8 leading-relaxed">
              Enter your website URL to instantly operationalize your brand persona and generate multi-channel content.
            </p>

            <form onSubmit={handleSubmit} className="space-y-4">
              <div className="relative group">
                <input
                  type="url"
                  id="url"
                  value={url}
                  onChange={(e) => setUrl(e.target.value)}
                  placeholder="https://yourbrand.com"
                  required
                  className="w-full px-5 py-4 rounded-xl border-2 border-zinc-100 bg-zinc-50 text-zinc-900 placeholder-zinc-400 font-medium focus:border-zinc-900 focus:ring-0 outline-none transition-all group-hover:border-zinc-300"
                />
                <div className="absolute inset-y-0 right-4 flex items-center pointer-events-none">
                  <span className="text-xs font-bold text-zinc-400 bg-zinc-100 px-2 py-1 rounded">URL</span>
                </div>
              </div>

              {error && (
                <div className="p-4 bg-red-50 text-red-600 text-sm font-medium rounded-xl flex items-start gap-2 animate-in fade-in slide-in-from-top-2">
                  <AlertCircle className="w-5 h-5 shrink-0" />
                  <span>{error}</span>
                </div>
              )}

              <button
                type="submit"
                disabled={isLoading}
                className="w-full py-4 px-6 bg-zinc-900 hover:bg-black text-white font-bold rounded-xl shadow-xl hover:shadow-2xl hover:-translate-y-0.5 transition-all disabled:opacity-70 disabled:cursor-not-allowed disabled:transform-none flex items-center justify-center gap-3"
              >
                {isLoading ? (
                  <>
                    <Loader2 className="w-5 h-5 animate-spin" />
                    <span>Analyzing Brand Architecture...</span>
                  </>
                ) : (
                  <>
                    <span>Generate Campaign</span>
                    <ArrowRight className="w-5 h-5" />
                  </>
                )}
              </button>
            </form>

            <div className="mt-8 flex items-center gap-6 text-zinc-400">
              <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider">
                <CheckCircle className="w-4 h-4 text-green-500" />
                <span>Brand DNA Analysis</span>
              </div>
              <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider">
                <CheckCircle className="w-4 h-4 text-green-500" />
                <span>Multi-Channel Assets</span>
              </div>
            </div>
          </div>
        </div>

        {/* Right Side: Visual */}
        <div className="bg-zinc-900 relative hidden md:block overflow-hidden">
          <div className="absolute inset-0 bg-[url('https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?q=80&w=2564&auto=format&fit=crop')] bg-cover bg-center opacity-40 mix-blend-overlay"></div>
          <div className="absolute inset-0 bg-gradient-to-br from-indigo-900/50 to-zinc-900/80"></div>

          <div className="relative h-full flex flex-col justify-between p-12 text-white">
            <div className="flex justify-end">
              <div className="bg-white/10 backdrop-blur-md border border-white/20 p-4 rounded-2xl w-64 transform rotate-6 hover:rotate-0 transition-transform duration-500 cursor-default">
                <div className="flex items-center gap-3 mb-3">
                  <div className="w-8 h-8 rounded-full bg-blue-500"></div>
                  <div className="h-2 w-20 bg-white/20 rounded"></div>
                </div>
                <div className="space-y-2">
                  <div className="h-2 w-full bg-white/10 rounded"></div>
                  <div className="h-2 w-4/5 bg-white/10 rounded"></div>
                </div>
              </div>
            </div>

            <div className="space-y-4">
              <blockquote className="text-xl font-medium leading-relaxed">
                "This AI completely transformed how we approach our monthly content calendars. It's like having a dedicated agency on speed dial."
              </blockquote>
              <div>
                <cite className="not-italic font-bold block">Sarah Jenks</cite>
                <span className="text-zinc-400 text-sm">CMO, TechFlow Inc.</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
