import React, { useState } from 'react';
import { Upload, Play, Settings, LogOut, Menu, X } from 'lucide-react';

export default function OpenShortsDashboard() {
  const [activeTab, setActiveTab] = useState('home');
  const [isMenuOpen, setIsMenuOpen] = useState(false);
  const [videoFile, setVideoFile] = useState(null);
  const [isProcessing, setIsProcessing] = useState(false);
  const [jobId, setJobId] = useState(null);
  const [status, setStatus] = useState('');

  const API_URL = import.meta.env.VITE_API_URL || 'https://openshorts-08ud.onrender.com';

  const handleFileUpload = (e) => {
    const file = e.target.files?.[0];
    if (file) {
      setVideoFile(file);
    }
  };

  const handleProcess = async () => {
    if (!videoFile) return;
    
    setIsProcessing(true);
    const formData = new FormData();
    formData.append('file', videoFile);
    formData.append('youtube_url', '');

    try {
      const response = await fetch(`${API_URL}/api/process`, {
        method: 'POST',
        body: formData,
        headers: {
          'X-Gemini-Key': 'sk-' + Math.random().toString(36).substring(7),
        },
      });
      
      const data = await response.json();
      if (data.job_id) {
        setJobId(data.job_id);
        setStatus('Processing started...');
        pollStatus(data.job_id);
      }
    } catch (error) {
      setStatus('Error: ' + error.message);
    }
  };

  const pollStatus = async (id) => {
    const interval = setInterval(async () => {
      try {
        const response = await fetch(`${API_URL}/api/status/${id}`);
        const data = await response.json();
        
        if (data.status === 'completed') {
          setStatus('Complete! Clips ready.');
          clearInterval(interval);
          setIsProcessing(false);
        } else if (data.status === 'failed') {
          setStatus('Processing failed.');
          clearInterval(interval);
          setIsProcessing(false);
        } else {
          setStatus(`Processing: ${data.status}...`);
        }
      } catch (error) {
        console.error('Poll error:', error);
      }
    }, 2000);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900">
      {/* Header */}
      <header className="border-b border-slate-700/50 bg-slate-900/50 backdrop-blur">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex justify-between items-center">
          <div className="flex items-center gap-2">
            <div className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-cyan-400 bg-clip-text text-transparent">
              🎬 OpenShorts
            </div>
          </div>
          <nav className="hidden md:flex gap-8">
            {['home', 'process', 'gallery'].map(tab => (
              <button
                key={tab}
                onClick={() => setActiveTab(tab)}
                className={`capitalize font-medium transition ${
                  activeTab === tab
                    ? 'text-blue-400 border-b-2 border-blue-400'
                    : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                {tab}
              </button>
            ))}
          </nav>
          <button className="md:hidden" onClick={() => setIsMenuOpen(!isMenuOpen)}>
            {isMenuOpen ? <X /> : <Menu />}
          </button>
        </div>
      </header>

      {/* Mobile Menu */}
      {isMenuOpen && (
        <div className="md:hidden bg-slate-800 border-b border-slate-700">
          <div className="px-4 py-3 flex flex-col gap-3">
            {['home', 'process', 'gallery'].map(tab => (
              <button
                key={tab}
                onClick={() => { setActiveTab(tab); setIsMenuOpen(false); }}
                className="capitalize text-left text-slate-300 hover:text-blue-400"
              >
                {tab}
              </button>
            ))}
          </div>
        </div>
      )}

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Home Tab */}
        {activeTab === 'home' && (
          <div className="space-y-8">
            <div className="text-center py-12">
              <h1 className="text-5xl font-bold text-white mb-4">
                Turn Long Videos Into Viral Clips
              </h1>
              <p className="text-xl text-slate-300 max-w-2xl mx-auto">
                AI-powered vertical video generator. Upload a video, and we'll automatically find the best moments for TikTok, Instagram Reels, and YouTube Shorts.
              </p>
            </div>

            <div className="grid md:grid-cols-3 gap-6">
              {[
                { icon: '🤖', title: 'AI Moment Detection', desc: 'Automatically finds viral moments' },
                { icon: '📱', title: 'Smart Cropping', desc: '9:16 format with face tracking' },
                { icon: '📝', title: 'Auto Subtitles', desc: 'Word-level timestamps' },
              ].map((feature, i) => (
                <div
                  key={i}
                  className="bg-slate-800/50 border border-slate-700/50 rounded-lg p-6 hover:border-blue-500/50 transition"
                >
                  <div className="text-4xl mb-3">{feature.icon}</div>
                  <h3 className="text-white font-semibold mb-2">{feature.title}</h3>
                  <p className="text-slate-400">{feature.desc}</p>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Process Tab */}
        {activeTab === 'process' && (
          <div className="max-w-2xl mx-auto">
            <div className="bg-slate-800/50 border border-slate-700/50 rounded-lg p-8">
              <h2 className="text-2xl font-bold text-white mb-6">Upload & Process Video</h2>

              <div className="space-y-6">
                {/* Upload Area */}
                <div className="border-2 border-dashed border-slate-600 rounded-lg p-8 text-center hover:border-blue-500 transition cursor-pointer">
                  <input
                    type="file"
                    accept="video/*"
                    onChange={handleFileUpload}
                    className="hidden"
                    id="video-upload"
                  />
                  <label htmlFor="video-upload" className="cursor-pointer">
                    <Upload className="mx-auto mb-3 text-slate-400" size={32} />
                    <p className="text-white font-semibold">
                      {videoFile ? videoFile.name : 'Drop video here or click to upload'}
                    </p>
                    <p className="text-sm text-slate-400 mt-2">MP4, MOV, WebM (up to 2GB)</p>
                  </label>
                </div>

                {/* Status */}
                {status && (
                  <div className="bg-blue-900/20 border border-blue-500/30 rounded-lg p-4">
                    <p className="text-blue-300">{status}</p>
                  </div>
                )}

                {/* Process Button */}
                <button
                  onClick={handleProcess}
                  disabled={!videoFile || isProcessing}
                  className="w-full bg-gradient-to-r from-blue-500 to-cyan-500 hover:from-blue-600 hover:to-cyan-600 disabled:opacity-50 disabled:cursor-not-allowed text-white font-semibold py-3 rounded-lg transition flex items-center justify-center gap-2"
                >
                  <Play size={20} />
                  {isProcessing ? 'Processing...' : 'Start Processing'}
                </button>

                {/* Info */}
                <div className="bg-slate-700/30 rounded-lg p-4 text-sm text-slate-300">
                  <p className="font-semibold mb-2">How it works:</p>
                  <ul className="space-y-1 text-xs">
                    <li>✓ AI analyzes your video</li>
                    <li>✓ Finds the best 3-15 viral moments</li>
                    <li>✓ Automatically crops to 9:16 format</li>
                    <li>✓ Adds subtitles and effects</li>
                  </ul>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Gallery Tab */}
        {activeTab === 'gallery' && (
          <div>
            <h2 className="text-2xl font-bold text-white mb-6">Your Clips</h2>
            <div className="bg-slate-800/50 border border-slate-700/50 rounded-lg p-8 text-center">
              <p className="text-slate-400">No clips yet. Upload and process a video to get started!</p>
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t border-slate-700/50 bg-slate-900/50 mt-16 py-8">
        <div className="max-w-7xl mx-auto px-4 text-center text-slate-400 text-sm">
          <p>&copy; 2024 OpenShorts. <a href="https://github.com/mutonby/openshorts" className="text-blue-400 hover:text-blue-300">View on GitHub</a></p>
        </div>
      </footer>
    </div>
  );
}
