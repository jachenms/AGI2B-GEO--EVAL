import React from 'react';
import { BarChart3, Mail, Phone, MapPin, ArrowRight } from 'lucide-react';

const Footer = () => {
  const footerLinks = {
    product: [
      { name: "功能特点", href: "#features" },
      { name: "使用方法", href: "#how-it-works" },
      { name: "定价方案", href: "#pricing" },
      { name: "API文档", href: "#api" }
    ],
    company: [
      { name: "关于我们", href: "#about" },
      { name: "博客", href: "#blog" },
      { name: "招聘信息", href: "#careers" },
      { name: "联系我们", href: "#contact" }
    ],
    resources: [
      { name: "帮助中心", href: "#help" },
      { name: "案例研究", href: "#cases" },
      { name: "白皮书", href: "#whitepapers" },
      { name: "常见问题", href: "#faq" }
    ],
    legal: [
      { name: "隐私政策", href: "#privacy" },
      { name: "服务条款", href: "#terms" },
      { name: "Cookie政策", href: "#cookies" },
      { name: "数据安全", href: "#security" }
    ]
  };

  const socialLinks = [
    { name: "微信：jachenms", href: "#wechat" },
    { name: "微博", href: "#weibo" },
    { name: "领英", href: "#linkedin" },
    { name: "抖音", href: "#tiktok" }
  ];

  return (
    <footer className="bg-slate-900 text-white">
      {/* Newsletter Section */}
      <div className="border-b border-slate-700">
        <div className="container mx-auto px-6 py-12">
          <div className="max-w-4xl mx-auto text-center">
            <h3 className="text-2xl font-bold mb-4">获取最新的AI优化洞察</h3>
            <p className="text-slate-300 mb-8">
              订阅我们的新闻通讯，第一时间获得AI引擎优化的最新策略、案例研究和行业趋势分析。
            </p>
            <div className="flex flex-col sm:flex-row max-w-md mx-auto gap-3">
              <input
                type="email"
                placeholder="输入您的邮箱地址"
                className="flex-1 px-4 py-3 rounded-lg bg-slate-800 border border-slate-700 text-white placeholder-slate-400 focus:border-blue-500 focus:outline-none"
              />
              <button className="bg-gradient-to-r from-blue-500 to-cyan-500 hover:from-blue-600 hover:to-cyan-600 px-6 py-3 rounded-lg font-semibold transition-colors duration-200 flex items-center justify-center">
                订阅
                <ArrowRight className="ml-2 h-4 w-4" />
              </button>
            </div>
            <p className="text-xs text-slate-400 mt-4">
              我们承诺保护您的隐私，不会发送垃圾邮件。您可以随时取消订阅。
            </p>
          </div>
        </div>
      </div>

      {/* Main Footer */}
      <div className="container mx-auto px-6 py-12">
        <div className="grid lg:grid-cols-6 gap-8">
          {/* Brand Section */}
          <div className="lg:col-span-2">
            <div className="flex items-center space-x-3 mb-6">
              <div className="w-10 h-10 bg-gradient-to-r from-blue-500 to-cyan-500 rounded-lg flex items-center justify-center">
                <BarChart3 className="h-6 w-6 text-white" />
              </div>
              <span className="text-2xl font-bold">AGI2B 品牌AI分析专家</span>
            </div>
            <p className="text-slate-300 mb-6 leading-relaxed">
              AGI2B专业的AI引擎优化分析平台，帮助品牌在ChatGPT、Perplexity和Gemini等AI引擎中获得更好的可见性和表现。
            </p>
            <div className="space-y-3 text-sm text-slate-400">
              <div className="flex items-center">
                <Mail className="h-4 w-4 mr-2" />
                jachenmsavaya@msn.com
              </div>
              <div className="flex items-center">
                <Phone className="h-4 w-4 mr-2" />
                微信：jachenms
              </div>
              <div className="flex items-center">
                <MapPin className="h-4 w-4 mr-2" />
                北京市朝阳区建国门外大街1号
              </div>
            </div>
          </div>

          {/* Product Links */}
          <div>
            <h4 className="text-lg font-semibold mb-4">产品</h4>
            <ul className="space-y-3">
              {footerLinks.product.map((link, index) => (
                <li key={index}>
                  <a
                    href={link.href}
                    className="text-slate-300 hover:text-white transition-colors duration-200 text-sm"
                  >
                    {link.name}
                  </a>
                </li>
              ))}
            </ul>
          </div>

          {/* Company Links */}
          <div>
            <h4 className="text-lg font-semibold mb-4">公司</h4>
            <ul className="space-y-3">
              {footerLinks.company.map((link, index) => (
                <li key={index}>
                  <a
                    href={link.href}
                    className="text-slate-300 hover:text-white transition-colors duration-200 text-sm"
                  >
                    {link.name}
                  </a>
                </li>
              ))}
            </ul>
          </div>

          {/* Resources Links */}
          <div>
            <h4 className="text-lg font-semibold mb-4">资源</h4>
            <ul className="space-y-3">
              {footerLinks.resources.map((link, index) => (
                <li key={index}>
                  <a
                    href={link.href}
                    className="text-slate-300 hover:text-white transition-colors duration-200 text-sm"
                  >
                    {link.name}
                  </a>
                </li>
              ))}
            </ul>
          </div>

          {/* Legal Links */}
          <div>
            <h4 className="text-lg font-semibold mb-4">法律条款</h4>
            <ul className="space-y-3">
              {footerLinks.legal.map((link, index) => (
                <li key={index}>
                  <a
                    href={link.href}
                    className="text-slate-300 hover:text-white transition-colors duration-200 text-sm"
                  >
                    {link.name}
                  </a>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </div>

      {/* Bottom Section */}
      <div className="border-t border-slate-700">
        <div className="container mx-auto px-6 py-6">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <div className="text-slate-400 text-sm mb-4 md:mb-0">
              © 2025 AGI2B 品牌AI分析专家. 保留所有权利.
            </div>
            
            {/* Social Links */}
            <div className="flex space-x-6">
              {socialLinks.map((social, index) => (
                <a
                  key={index}
                  href={social.href}
                  className="text-slate-400 hover:text-white transition-colors duration-200 text-sm"
                >
                  {social.name}
                </a>
              ))}
            </div>
          </div>
          
          {/* Additional Information */}
          <div className="mt-4 pt-4 border-t border-slate-800">
            <p className="text-xs text-slate-500 text-center leading-relaxed mb-3">
              本平台受相关使用条款管辖。AI分析结果由机器学习算法生成，仅供参考，不构成专业建议。
              我们致力于保护用户隐私和数据安全，严格遵守相关法律法规。
            </p>
            
            {/* Copyright and Legal Notice */}
            <div className="bg-slate-800/50 rounded-lg p-4 border border-slate-700">
              <p className="text-xs text-slate-300 text-center leading-relaxed font-medium">
                <span className="text-orange-400 font-semibold">重要声明：</span>
                本平台由 <span className="text-blue-400 font-semibold">JACKSON CHEN</span> 开发，
                所有专利及知识产权归属于 <span className="text-cyan-400 font-semibold">AGI2B</span>。
                <br />
                <span className="text-red-400 font-semibold">严禁任何形式的抄袭、复制或未授权使用，违者将面临法律诉讼。</span>
              </p>
              <p className="text-xs text-slate-400 text-center mt-2">
                Platform developed by JACKSON CHEN | Patents owned by AGI2B | Unauthorized copying prohibited
              </p>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;