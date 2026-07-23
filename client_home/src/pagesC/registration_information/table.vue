<template>
  <view class="page_diy_table page_registration_information_table" :style="{ paddingTop: vuex_custom_bar_height + 'px' }">
    <tn-nav-bar backUrl="/pages/user/index">报名信息列表</tn-nav-bar>
    <view class="page-list" id="page_diy_table">
      <!-- 筛选模块(开始) -->
      <view class="search-wrap">
        <!-- 搜索栏 -->
        <uni-forms :modelValue="query" labelWidth="70px">
            <uni-forms-item label="活动名称" name="activity_name">
                <uni-easyinput type="text" v-model="query.activity_name" placeholder="活动名称" />
              </uni-forms-item>
              <uni-forms-item label="活动类型" name="activity_type">
                <uni-easyinput type="text" v-model="query.activity_type" placeholder="活动类型" />
              </uni-forms-item>
                              </uni-forms>
        <!-- /搜索栏 -->
        <view class="search-btn-wrap">
          <view class="me-btn btn-reset" @click="reset()"> 重置 </view>
          <view class="me-btn btn-search" @click="search_()"> 查询 </view>
        </view>
		<view class="toolbar">
				        		</view>
      </view>
      <!-- 列表 -->
      <view class="list-wrap-row">
        <view v-for="(o, i) in list" :key="i" class="list-item">
          <view class="item-row " v-if="1 && $check_field('get','activity_name')">
            <view class="label" v-if="true">
              <span>活动名称</span>
            </view>
              <view class="value">
                              <span>{{ o['activity_name'] }}</span>
                          </view>
            </view>
          <view class="item-row " v-if="1 && $check_field('get','activity_type')">
            <view class="label" v-if="true">
              <span>活动类型</span>
            </view>
              <view class="value">
                              <span>{{ o['activity_type'] }}</span>
                          </view>
            </view>
          <view class="item-row " v-if="0 && $check_field('get','activity_time')">
            <view class="label" v-if="true">
              <span>活动时间</span>
            </view>
              <view class="value">
                              <span>{{ o['activity_time'] }}</span>
                          </view>
            </view>
          <view class="item-row " v-if="0 && $check_field('get','activity_location')">
            <view class="label" v-if="true">
              <span>活动地点</span>
            </view>
              <view class="value">
                              <span>{{ o['activity_location'] }}</span>
                          </view>
            </view>
          <view class="item-row " v-if="0 && $check_field('get','community_users')">
            <view class="label" v-if="true">
              <span>社团用户</span>
            </view>
              <view class="value">
              <span>{{ get_user_community_users(o['community_users']) }}</span>
            </view>
            </view>
          <view class="item-row " v-if="0 && $check_field('get','community_name')">
            <view class="label" v-if="true">
              <span>社团名称</span>
            </view>
              <view class="value">
                              <span>{{ o['community_name'] }}</span>
                          </view>
            </view>
          <view class="item-row " v-if="0 && $check_field('get','regular_user')">
            <view class="label" v-if="true">
              <span>普通用户</span>
            </view>
              <view class="value">
              <span>{{ get_user_regular_user(o['regular_user']) }}</span>
            </view>
            </view>
          <view class="item-row " v-if="1 && $check_field('get','user_name')">
            <view class="label" v-if="true">
              <span>用户姓名</span>
            </view>
              <view class="value">
                              <span>{{ o['user_name'] }}</span>
                          </view>
            </view>
          <view class="item-row " v-if="0 && $check_field('get','number_of_registrations')">
            <view class="label" v-if="true">
              <span>报名人数</span>
            </view>
              <view class="value">
                              <span>{{ o['number_of_registrations'] }}</span>
                          </view>
            </view>
          <view class="item-row " v-if="1 && $check_field('get','registration_date')">
            <view class="label" v-if="true">
              <span>报名日期</span>
            </view>
              <view class="value">
                              <span>{{ $toTime(o['registration_date'], 'yyyy-MM-dd') }}</span>
                          </view>
            </view>
          <view class="item-row " v-if="0 && $check_field('get','registration_notes')">
            <view class="label" v-if="true">
              <span>报名备注</span>
            </view>
              <view class="value">
                              <span>{{ o['registration_notes'] }}</span>
                          </view>
            </view>
          <view class="item-row diy-image" v-if="0 && $check_field('get','check_in_qr_code')">
            <view class="label" v-if=" false">
              <span>签到二维码</span>
            </view>
              <view class="value diy_img">
              <image :src="$fullImgUrl(o['check_in_qr_code'])" width="100%" height="100" />
            </view>
            </view>
          <view class="content">
          </view>
          <view class="operate-bar">
            <view width="100%" class="me-btn btn-delete" @click="delInfo(i)"
                  v-if="$check_action('/registration_information/table', 'del') || $check_action('/registration_information/view', 'del')">
              删除
            </view>
            <view width="100%" class="me-btn btn-info" @click="$navTo('/pagesC/registration_information/view?' + field + '=' + o[field])"
                  v-if="$check_action('/registration_information/table', 'set') || $check_action('/registration_information/view', 'set') || $check_action('/registration_information/view', 'get')">
              详情
            </view>
      <!--跨表按钮-->
			              <view width="100%" class="me-btn btn-pay"
                    v-if="$check_action('/check_in_information/view', 'add') && !o.check_in_information_limit && !o.check_in_information_status_limit"
                    @click="to_form('/pagesC/check_in_information/view', o)">
                <span>签到</span>
              </view>
			            </view>
        </view>
      </view>
      <!-- /列表 -->
      <!-- 分页器 -->
      <uni-pagination
        class="pager"
        show-icon="true"
        :total="count"
        :pageSize="query.size"
        :current="query.page"
        @change="page_change"
      ></uni-pagination>
      <!-- /分页器 -->
    </view>
                                                                                                                                                                                                                                                        <dateRangePicker
          style="z-index: 9999;"
          :show="registration_date_date_range_picker_show"
          :minYear="2022"
          @close="registration_date_date_range_picker_show=false"
          @confirm="registration_date_date_range_picker_confirm"
        />
                                                                            </view>
</template>
<script>
import mixin from '@/libs/mixins/page.js';
import dateRangePicker from '@/components/date-range-picker/date-range-picker.vue';
import DateSelector from '@/components/dengrq-datetime-picker/dateSelector/index.vue';

										
export default {
  mixins: [mixin],
  components: {
    dateRangePicker,
    DateSelector,
  },
  data() {
    return {
      // 获取数据地址
      url_get_list: '~/api/registration_information/get_list?like=1',
      url_del: '~/api/registration_information/del',

      // 字段ID
      field: 'registration_information_id',
      // 查询
      query: {
        size: 7,
        page: 1,
              activity_name: "",
                    activity_type: "",
                                  login_time: '',
        create_time: '',
      },
												      // 数据
      list: [],
                                                          // 用户列表
      list_user_community_users: [],
                                    // 用户列表
      list_user_regular_user: [],
                                          registration_date_date_range_picker_show: false,
    registration_date_date_text: '请选择报名日期',
                          };
  },
  methods: {
                                          registration_date_date_range_picker_confirm(date) {
      this.query.registration_date_min = date[0];
      this.query.registration_date_max = date[1];
      this.registration_date_date_text = `${date[0]} - ${date[1]}`;
      this.search_();
    },
    registration_date_date_select_clear() {
      this.query.registration_date_min = '';
      this.query.registration_date_max = '';
      this.registration_date_date_text = '请选择报名日期';
      this.search_();
    },
            												    search_() {
      this.query.page = 1;
      this.get_list();
    },
    /**
     * 重置
     */
    reset: function reset() {
                                            this.registration_date_date_range_picker_show = false;
    this.registration_date_date_text = '请选择报名日期';
                uni.clear(this.query);
      uni.push(this.query, this.config);
      this.get_list();
    },
    get_list_before(param){
      var user_group = this.user.user_group;
      if(user_group != "管理员"){
          let sqlwhere = "(";
                                                          if(user_group=="社团用户"){
          sqlwhere+= "community_users = " + this.user.user_id + " or ";
        }
                                  if(user_group=="普通用户"){
          sqlwhere+= "regular_user = " + this.user.user_id + " or ";
        }
                                                                    if (sqlwhere.length>1){
          sqlwhere = sqlwhere.substr(0,sqlwhere.length-4);
          sqlwhere += ")";
          param["sqlwhere"] = sqlwhere;
        }
        }
      return param;
    },
    async delInfo(v) {
      let _this = this;
      let type = this.list[v];
			let res
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    uni.showModal({
        title: '删除',
        content: '此操作将永久删除该文件, 是否继续?',
        success: function (res) {
          if (res.confirm) {
            let list = [v];
            _this.delAll(list);
          } else if (res.cancel) {
            console.log('用户点击取消');
          }
        },
      });
    },
	get_list_after(param){
	      let _this = this;
		        			_this.list.map((item) => {
				_this.$set(item, '_status_limit', false);
							})
							_this.list.map((item) => {
				_this.$set(item, '_status_limit', false);
							})
		    				  _this.list.map((item) => {
			let param = {
			  source_table: "registration_information",
			  source_id: item.registration_information_id,
			  source_user_id: _this.user.user_id
			};
			if(item.check_in_information_limit_times > 0){
			  _this.$get("~/api/check_in_information/count",param,(result)=>{
			  	if(result){
			  	  if(result.result >= item.check_in_information_limit_times){
			  		_this.$set(item,'check_in_information_limit',true);
			  	  }else{
			  		_this.$set(item,'check_in_information_limit',false);
			  	  }
				}
			  })
			}else{
			  _this.$set(item,'check_in_information_limit',false);
			}
			Object.assign(item, param)
		  })
			  	  	},
                                          /**
     * 获取社团用户用户列表
     */
    async get_list_user_community_users() {
      var json = await this.$get("~/api/user/get_list?user_group=社团用户");
      if(json.result && json.result.list){
        this.list_user_community_users = json.result.list;
      }
      else if(json.error){
        console.error(json.error);
      }
    },

    get_user_community_users(id){
      let obj = this.list_user_community_users;
      let ret = "";
      for(let i=0;i<obj.length;i++){
        if(obj[i].user_id==id){
          ret = obj[i].nickname+"-"+obj[i].username;
        }
      }
      return ret;
    },
                      /**
     * 获取普通用户用户列表
     */
    async get_list_user_regular_user() {
      var json = await this.$get("~/api/user/get_list?user_group=普通用户");
      if(json.result && json.result.list){
        this.list_user_regular_user = json.result.list;
      }
      else if(json.error){
        console.error(json.error);
      }
    },

    get_user_regular_user(id){
      let obj = this.list_user_regular_user;
      let ret = "";
      for(let i=0;i<obj.length;i++){
        if(obj[i].user_id==id){
          ret = obj[i].nickname+"-"+obj[i].username;
        }
      }
      return ret;
    },
                                              },
  created() {
                            this.get_list_user_community_users();
                  this.get_list_user_regular_user();
                        },
};
</script>

<style lang="scss" scoped>
  @import 'styles/pagesC/index.scss';
  .num_range {
    display: flex;
    align-items: center;
    font-size: 28px;
  }
  .date_select {
    position: relative;
    text-align: center;
    padding: 8px 0;
    border: 1px solid #e5e5e5;
    border-radius: 5px;
    color: #6a6a6a;
  }

  .date_select_clear {
    position: absolute;
    right: 10px;
    top: 50%;
    transform: translateY(-50%);
  }

  /* 弹窗样式 */
  .popup-mask {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background-color: rgba(0, 0, 0, 0.5);
    z-index: 999;
  }

  .date-selector-popup {
    position: fixed;
    left: 0;
    right: 0;
    bottom: 0;
    background-color: #fff;
    border-radius: 16px 16px 0 0;
    z-index: 1000;
    transform: translateY(100%);
    transition: transform 0.3s ease;
    max-height: 80vh;
    display: flex;
    flex-direction: column;
  }

  .date-selector-popup.popup-show {
    transform: translateY(0);
  }

  .popup-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 16px 20px;
    border-bottom: 1px solid #f0f0f0;
    flex-shrink: 0;
  }

  .popup-title {
    font-size: 18px;
    font-weight: 600;
    color: #333;
  }

  .popup-close {
    width: 32px;
    height: 32px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
    color: #666;
    cursor: pointer;
  }

  .popup-content {
    flex: 1;
    overflow-y: auto;
    padding: 20px;
  }
</style>