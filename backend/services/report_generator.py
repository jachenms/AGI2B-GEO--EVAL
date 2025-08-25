from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
import io
from datetime import datetime
from typing import Dict, Any

class BrandAnalysisReportGenerator:
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """设置自定义样式"""
        # 标题样式
        self.styles.add(ParagraphStyle(
            name='ChineseTitle',
            parent=self.styles['Title'],
            fontSize=18,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.HexColor('#1f2937')
        ))
        
        # 副标题样式
        self.styles.add(ParagraphStyle(
            name='ChineseHeading2',
            parent=self.styles['Heading2'],
            fontSize=14,
            spaceAfter=12,
            spaceBefore=20,
            textColor=colors.HexColor('#374151')
        ))
        
        # 正文样式
        self.styles.add(ParagraphStyle(
            name='ChineseNormal',
            parent=self.styles['Normal'],
            fontSize=10,
            spaceAfter=6,
            alignment=TA_JUSTIFY,
            textColor=colors.HexColor('#4b5563')
        ))
    
    def generate_report(self, analysis_data: Dict[Any, Any]) -> bytes:
        """生成品牌分析PDF报告"""
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=18
        )
        
        # 构建报告内容
        story = []
        
        # 报告标题
        story.append(Paragraph(f"{analysis_data['company_name']} 品牌AI分析报告", self.styles['ChineseTitle']))
        story.append(Spacer(1, 12))
        
        # 报告基本信息
        info_data = [
            ['公司名称', analysis_data['company_name']],
            ['地理范围', analysis_data['location']],
            ['主营业务', analysis_data['products']],
            ['所属行业', analysis_data['industry']],
            ['分析日期', datetime.now().strftime('%Y年%m月%d日')],
        ]
        
        info_table = Table(info_data, colWidths=[2*inch, 4*inch])
        info_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#f3f4f6')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e5e7eb'))
        ]))
        
        story.append(info_table)
        story.append(Spacer(1, 20))
        
        # 执行摘要
        story.append(Paragraph("执行摘要", self.styles['ChineseHeading2']))
        
        summary_text = f"""
        本报告对{analysis_data['company_name']}在AI搜索引擎中的品牌表现进行了综合分析。
        基于ChatGPT、Perplexity和Gemini三大AI引擎的分析结果，该品牌获得了{analysis_data['overall_score']}分的综合评分，
        品牌原型为{analysis_data['brand_archetype']}，在竞争中处于{analysis_data['competitive_position']}地位。
        
        分析显示，该品牌在AI搜索中的声量份额为{analysis_data['share_of_voice']}%，
        整体品牌情感为{analysis_data['sentiment']['overall']}（评分{analysis_data['sentiment']['score']}/5.0）。
        """
        
        story.append(Paragraph(summary_text, self.styles['ChineseNormal']))
        story.append(Spacer(1, 20))
        
        # 综合评分
        story.append(Paragraph("综合评分分析", self.styles['ChineseHeading2']))
        
        score_data = [
            ['评估维度', '得分', '表现等级'],
            ['整体AI表现', f"{analysis_data['overall_score']}/100", self._get_performance_level(analysis_data['overall_score'])],
            ['品牌情感', f"{analysis_data['sentiment']['score']}/5.0", self._get_sentiment_level(analysis_data['sentiment']['score'])],
            ['声量份额', f"{analysis_data['share_of_voice']}%", self._get_voice_level(analysis_data['share_of_voice'])],
            ['竞争地位', analysis_data['competitive_position'], analysis_data['competitive_position']]
        ]
        
        score_table = Table(score_data, colWidths=[2*inch, 1.5*inch, 2.5*inch])
        score_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3b82f6')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e5e7eb')),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9fafb')])
        ]))
        
        story.append(score_table)
        story.append(Spacer(1, 20))
        
        # AI引擎分析详情
        story.append(Paragraph("AI引擎分析详情", self.styles['ChineseHeading2']))
        
        ai_data = [['AI引擎', '情感评分', '分析要点']]
        for engine, score in analysis_data['sentiment']['breakdown'].items():
            ai_data.append([engine, f"{score}/5.0", "品牌在该平台表现良好"])
        
        ai_table = Table(ai_data, colWidths=[2*inch, 1.5*inch, 2.5*inch])
        ai_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#10b981')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e5e7eb')),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0fdf4')])
        ]))
        
        story.append(ai_table)
        story.append(Spacer(1, 20))
        
        # 品牌叙事主题
        story.append(Paragraph("品牌叙事主题", self.styles['ChineseHeading2']))
        
        themes_text = "基于AI引擎分析，识别出以下核心品牌叙事主题：\n\n"
        for i, theme in enumerate(analysis_data['narrative_themes'], 1):
            themes_text += f"{i}. {theme}\n"
        
        story.append(Paragraph(themes_text, self.styles['ChineseNormal']))
        story.append(Spacer(1, 20))
        
        # 品牌优势
        story.append(Paragraph("品牌优势分析", self.styles['ChineseHeading2']))
        
        strengths_text = "当前品牌在AI搜索中的主要优势：\n\n"
        for i, strength in enumerate(analysis_data['strengths'], 1):
            strengths_text += f"• {strength}\n"
        
        story.append(Paragraph(strengths_text, self.styles['ChineseNormal']))
        story.append(Spacer(1, 20))
        
        # 改进建议
        story.append(Paragraph("改进建议", self.styles['ChineseHeading2']))
        
        improvements_text = "基于分析结果，建议重点关注以下改进方向：\n\n"
        for i, improvement in enumerate(analysis_data['improvements'], 1):
            improvements_text += f"{i}. {improvement}\n"
        
        story.append(Paragraph(improvements_text, self.styles['ChineseNormal']))
        story.append(Spacer(1, 20))
        
        # 竞争对手分析
        story.append(Paragraph("竞争对手分析", self.styles['ChineseHeading2']))
        
        competitor_data = [['竞争对手', 'AI表现评分', '竞争地位']]
        for competitor in analysis_data['competitors']:
            competitor_data.append([
                competitor['name'],
                f"{competitor['score']}/100",
                competitor['position']
            ])
        
        competitor_table = Table(competitor_data, colWidths=[2*inch, 2*inch, 2*inch])
        competitor_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#f59e0b')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e5e7eb')),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fffbeb')])
        ]))
        
        story.append(competitor_table)
        story.append(Spacer(1, 20))
        
        # 结论和下一步行动
        story.append(Paragraph("结论和建议", self.styles['ChineseHeading2']))
        
        conclusion_text = f"""
        基于对{analysis_data['company_name']}的综合AI引擎分析，该品牌在数字化时代的AI搜索表现
        {self._get_performance_conclusion(analysis_data['overall_score'])}。
        
        建议企业：
        1. 持续优化数字化内容策略，提升AI搜索可见性
        2. 加强品牌叙事一致性，确保在各AI平台的表现统一
        3. 定期监控和分析竞争对手在AI引擎中的表现变化
        4. 建立系统性的AI引擎优化（AEO）管理流程
        
        通过持续的优化和监控，相信{analysis_data['company_name']}能够在AI时代获得更好的品牌表现和市场竞争力。
        """
        
        story.append(Paragraph(conclusion_text, self.styles['ChineseNormal']))
        
        # 生成PDF
        doc.build(story)
        
        buffer.seek(0)
        return buffer.getvalue()
    
    def _get_performance_level(self, score: int) -> str:
        """获取表现等级"""
        if score >= 80:
            return "优秀"
        elif score >= 65:
            return "良好"
        elif score >= 50:
            return "一般"
        else:
            return "需要改进"
    
    def _get_sentiment_level(self, score: float) -> str:
        """获取情感等级"""
        if score >= 4.0:
            return "非常积极"
        elif score >= 3.5:
            return "积极"
        elif score >= 3.0:
            return "中性"
        elif score >= 2.5:
            return "偏消极"
        else:
            return "消极"
    
    def _get_voice_level(self, percentage: int) -> str:
        """获取声量等级"""
        if percentage >= 70:
            return "高声量"
        elif percentage >= 50:
            return "中等声量"
        elif percentage >= 30:
            return "低声量"
        else:
            return "声量不足"
    
    def _get_performance_conclusion(self, score: int) -> str:
        """获取表现结论"""
        if score >= 80:
            return "表现优异，在AI搜索中具有强大的品牌影响力"
        elif score >= 65:
            return "表现良好，具有稳定的品牌认知度"
        elif score >= 50:
            return "表现一般，有较大的优化空间"
        else:
            return "需要重点关注和改进，以提升AI搜索表现"